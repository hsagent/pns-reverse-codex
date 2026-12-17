"""Stale and partial APK plans must fail before a live tool is consulted."""
import copy
from contextlib import chdir,redirect_stdout
from dataclasses import replace
import io
import hashlib
import json
from pathlib import Path
import runpy
import sys
from tempfile import TemporaryDirectory
import types
import unittest
from unittest.mock import Mock,patch

from pns_minigamer.core.block_stacker import normalize_snapshot
from pns_minigamer.core.block_stacker_full_buffer import FullBufferLimits
from pns_minigamer.core.block_stacker_apk_rules import simulate_apk_placement
from pns_minigamer.core.block_stacker_score import ScoreState
from pns_minigamer.core.block_stacker_plan_guard import validate_apk_plan,rebase_apk_plan
from pns_minigamer.plan_block_stacker import plan_file


class ApkPlanGuardTests(unittest.TestCase):
    def setUp(self):
        self.temp=TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.path=Path(self.temp.name)/'before.json'
        data={'cards':[],'cells':[1,2,3,8],'score':0,'lockScoreCells':{},
              'waits':[{'id':1,'cellId':0,'layers':[{'colour':1,'count':1}]},
                       {'id':2,'cellId':0,'layers':[{'colour':2,'count':1}]}],'refreshs':[]}
        self.path.write_text(json.dumps(data),encoding='utf-8')
        self.initial=normalize_snapshot(data)
        self.sha=hashlib.sha256(self.path.read_bytes()).hexdigest()
        self.plan=json.loads(json.dumps(plan_file(self.path,limits=FullBufferLimits(4,200,1))))
        self.action=tuple(self.plan['selected_plan'][0]['action'])

    def check(self,plan=None,**options):
        args=dict(source_sha256=self.sha,action=self.action);args.update(options)
        return validate_apk_plan(self.initial,self.plan if plan is None else plan,**args)

    def test_entire_route_replays_without_mutation(self):
        saved=copy.deepcopy(self.plan)
        check=self.check()
        self.assertEqual(check.replayed_placements,2)
        self.assertTrue(check.summary()['full_buffer_consumed'])
        self.assertFalse(check.summary()['goal_reached'])
        self.assertEqual(self.plan,saved)

    def test_wrong_source_profile_action_and_false_coverage_reject(self):
        for changes in ({'source_sha256':'0'*64},{'rules_id':'native'},
                        {'known_buffer_cards':1},{'goal':450},{'unknown_future_predicted':True},
                        {'game_input_sent':True},{'terminal_free_cells':0}):
            with self.subTest(changes=changes),self.assertRaises(ValueError):
                self.check(self.plan|changes)
        with self.assertRaises(ValueError):
            self.check(action=(999,1))

    def test_reviewed_first_cell_filter_is_enforced_during_pre_input_replay(self):
        plan=copy.deepcopy(self.plan)
        plan['first_cells']=[self.action[1]]
        self.assertEqual(self.check(plan).replayed_placements,2)
        for cells in ([999],[self.action[1],self.action[1]],['2'],[]):
            invalid=copy.deepcopy(plan);invalid['first_cells']=cells
            with self.subTest(cells=cells),self.assertRaises(ValueError):self.check(invalid)

    def test_each_endpoint_score_mechanics_and_unlock_event_is_checked(self):
        for field,value in (('score_after',12),('source_steps',['1_2']),('unlock_events',[{}])):
            plan=copy.deepcopy(self.plan);plan['selected_plan'][-1][field]=value
            with self.subTest(field=field),self.assertRaises(ValueError):self.check(plan)
        plan=copy.deepcopy(self.plan);plan['selected_plan'][-1]['expected']['score']=7
        with self.assertRaises(ValueError):self.check(plan)

    def test_overflow_in_a_later_move_rejects_the_whole_route(self):
        calls=[]
        def later_overflow(state,*action):
            result=simulate_apk_placement(state,*action)
            calls.append(action)
            return replace(result,combo_state=ScoreState(8,6)) if len(calls)==2 else result
        with patch('pns_minigamer.core.block_stacker_plan_guard.simulate_apk_placement',later_overflow):
            with self.assertRaisesRegex(ValueError,'overflow'):self.check()
        self.assertEqual(len(calls),2)

    def test_profitable_or_resource_limited_prefix_is_never_a_full_plan(self):
        plan=copy.deepcopy(self.plan);plan['selected_plan']=plan['selected_plan'][:1]
        plan['full_buffer_consumed']=False
        with self.assertRaisesRegex(ValueError,'complete surviving'):
            self.check(plan)

    def test_rebase_requires_exact_actual_refresh_or_completed_first_move(self):
        rebased=rebase_apk_plan(self.plan,previous_state=self.initial,previous_sha256=self.sha,
            current_state=replace(self.initial,cells=tuple(reversed(self.initial.cells))),
            current_sha256='a'*64)
        self.assertEqual(rebased['source_sha256'],'a'*64)
        after=self.check().first_result.snapshot
        suffix=rebase_apk_plan(self.plan,previous_state=self.initial,previous_sha256=self.sha,
            current_state=after,current_sha256='b'*64,completed_action=self.action)
        self.assertEqual(len(suffix['selected_plan']),1)
        with self.assertRaises(ValueError):
            rebase_apk_plan(self.plan,previous_state=self.initial,previous_sha256=self.sha,
                current_state=replace(after,score=10),current_sha256='c'*64,completed_action=self.action)

    def test_rebased_suffix_drops_the_previous_screens_first_cell_filter(self):
        previous=copy.deepcopy(self.plan)
        previous['first_cells']=[self.action[1]]
        first=self.check(previous).first_result
        suffix=rebase_apk_plan(previous,previous_state=self.initial,previous_sha256=self.sha,
            current_state=first.snapshot,current_sha256='d'*64,completed_action=self.action)
        self.assertNotIn('first_cells',suffix)
        self.assertEqual(len(suffix['selected_plan']),1)

    def test_new_preview_invalidates_old_buffer_coverage(self):
        card=self.initial.waits[0]
        extended=replace(self.initial,refreshs=((replace(card,card_id=3),),))
        result=rebase_apk_plan(self.plan,previous_state=self.initial,previous_sha256=self.sha,
            current_state=extended,current_sha256='a'*64)
        self.assertIsNone(result)

    def test_adb_apk_entrypoint_needs_full_plan_before_writes_or_device_access(self):
        here=Path(__file__).resolve().parents[2]/'work/pns-minigamer-decompile/notes/native-analysis'
        pil=types.ModuleType('PIL');pil.Image=pil.ImageChops=object()
        machine=types.ModuleType('case_machine');machine.device_serial=lambda:'emulator-5556'
        machine.tool_path=Mock(side_effect=AssertionError('No device access'))
        with patch.dict(sys.modules,{'PIL':pil,'case_machine':machine}):
            module=runpy.run_path(str(here/'adb_stacker_step.py'))
        for extra in ([],['--full-buffer-plan',str(self.path)]):
            args=['step','--before',str(self.path),'--card',str(self.action[0]),
                  '--cell',str(self.action[1]),'--source','108','542',
                  '--prefix',str(Path(self.temp.name)/'not-sent'),'--rules-profile','huawei-apk',*extra]
            with patch.object(sys,'argv',args),self.assertRaises(ValueError):module['main']()
        self.assertFalse(list(Path(self.temp.name).glob('not-sent-*')))
        machine.tool_path.assert_not_called()

    def test_relative_prefix_can_publish_verified_checkpoint_after_one_input(self):
        here=Path(__file__).resolve().parents[2]/'work/pns-minigamer-decompile/notes/native-analysis'
        pil=types.ModuleType('PIL');pil.Image=pil.ImageChops=object()
        machine=types.ModuleType('case_machine');machine.device_serial=lambda:'emulator-5556'
        machine.tool_path=Mock(side_effect=AssertionError('No real tool access'))
        with patch.dict(sys.modules,{'PIL':pil,'case_machine':machine}):
            module=runpy.run_path(str(here/'adb_stacker_step.py'))
        local=Path(self.temp.name)/'notes/native-analysis';local.mkdir(parents=True)
        plan=Path(self.temp.name)/'plan.json';plan.write_text(json.dumps(self.plan))
        first=self.check().first_result
        refresh=types.ModuleType('refresh_stacker')
        def verified(prefix,expected):
            self.assertTrue(prefix.is_absolute())
            prefix.with_name(prefix.name+'-server.json').write_text(json.dumps(first.snapshot.to_dict()))
            from pns_minigamer.core.block_stacker_checkpoint import compare_checkpoint
            return first.snapshot,compare_checkpoint(expected,first.snapshot)
        refresh.refresh=verified
        image=Mock();image.crop.return_value.get_flattened_data.return_value=[(255,0,0)]*1600
        image.getpixel.return_value=(180,180,180)
        sent=Mock()
        module['main'].__globals__.update(HERE=local,focused=Mock(),screen=Mock(return_value=image),adb=sent)
        args=['step','--before',str(self.path),'--card',str(self.action[0]),'--cell',str(self.action[1]),
              '--source','108','542','--prefix','relative','--rules-profile','huawei-apk',
              '--full-buffer-plan',str(plan)]
        with chdir(local),patch.object(sys,'argv',args),patch.dict(sys.modules,{'refresh_stacker':refresh}), \
                patch.object(module['time'],'sleep'),redirect_stdout(io.StringIO()):
            module['main']()
        pointer=json.loads((local.parent/'block-stacker-live-checkpoint.json').read_text())
        self.assertEqual(pointer['action'],list(self.action))
        self.assertEqual(pointer['server'],'native-analysis/relative-server.json')
        self.assertEqual(pointer['status'],'full_server_endpoint_confirmed')
        sent.assert_called_once()
        machine.tool_path.assert_not_called()

    def test_existing_relative_prefix_is_rejected_before_any_input(self):
        here=Path(__file__).resolve().parents[2]/'work/pns-minigamer-decompile/notes/native-analysis'
        pil=types.ModuleType('PIL');pil.Image=pil.ImageChops=object()
        machine=types.ModuleType('case_machine');machine.device_serial=lambda:'emulator-5556'
        machine.tool_path=Mock(side_effect=AssertionError('No real tool access'))
        with patch.dict(sys.modules,{'PIL':pil,'case_machine':machine}):
            module=runpy.run_path(str(here/'adb_stacker_step.py'))
        local=Path(self.temp.name);(local/'existing-audit.json').write_text('{}')
        args=['step','--before',str(self.path),'--card','1','--cell','1','--source','108','542',
              '--prefix','existing','--rules-profile','huawei-apk']
        with chdir(local),patch.object(sys,'argv',args),self.assertRaisesRegex(ValueError,'prefix already exists'):
            module['main']()
        machine.tool_path.assert_not_called()

    def test_explicit_pause_marker_prevents_tools_and_evidence_writes(self):
        here=Path(__file__).resolve().parents[2]/'work/pns-minigamer-decompile/notes/native-analysis'
        pil=types.ModuleType('PIL');pil.Image=pil.ImageChops=object()
        machine=types.ModuleType('case_machine');machine.device_serial=lambda:'emulator-5556'
        machine.tool_path=Mock(side_effect=AssertionError('No real tool access'))
        with patch.dict(sys.modules,{'PIL':pil,'case_machine':machine}):
            module=runpy.run_path(str(here/'adb_stacker_step.py'))
        local=Path(self.temp.name);stop=local/'pause';stop.touch()
        args=['step','--before',str(self.path),'--card','1','--cell','1','--source','108','542',
              '--prefix',str(local/'not-sent'),'--stop-file',str(stop),'--rules-profile','huawei-apk']
        with patch.object(sys,'argv',args),self.assertRaisesRegex(ValueError,'Explicit stop'):
            module['main']()
        self.assertFalse(list(local.glob('not-sent-*')))
        machine.tool_path.assert_not_called()


if __name__=='__main__':unittest.main()
