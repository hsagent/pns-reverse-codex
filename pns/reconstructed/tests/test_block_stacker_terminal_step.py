"""The terminal UI path sends one checked card and cannot certify its own win."""
from contextlib import redirect_stdout
import hashlib
import io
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
from pns_minigamer.plan_block_stacker import plan_file


class TerminalStepTests(unittest.TestCase):
    def setUp(self):
        self.temp=TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        self.before=self.root/'before.json';self.plan_path=self.root/'plan.json'
        self.raw={'cards':[],'cells':list(range(1,36)),'score':599,
                  'waits':[{'id':7,'cellId':0,'layers':[{'colour':1,'count':10}]}],
                  'refreshs':[],'lockScoreCells':{},'lockScoreCards':{}}
        self.make_plan()
        fake=types.ModuleType('adb_stacker_step')
        fake.HERE=self.root;fake.SERIAL='emulator-5556';fake.adb=Mock();fake.focused=Mock()
        fake.cell_targets=lambda cell,cells:((193,156),(193,182),None)
        image=Mock();image.size=(400,650)
        image.crop.return_value.get_flattened_data.return_value=[(255,0,0)]*1600
        image.getpixel.return_value=(180,180,180)
        def screenshot(path):path.write_bytes(b'screen:'+path.name.encode());return image
        fake.screen=Mock(side_effect=screenshot);self.device=fake
        script=Path(__file__).resolve().parents[2]/'work/pns-minigamer-decompile/notes/native-analysis/adb_stacker_finish.py'
        with patch.dict(sys.modules,{'adb_stacker_step':fake}):
            self.module=runpy.run_path(str(script))
        self.reviewed=self.root/'reviewed.png';self.reviewed.write_bytes(b'reviewed')
        self.action=tuple(self.plan['selected_plan'][0]['action'])
        self.args=['finish','--before',str(self.before),'--plan',str(self.plan_path),
                   '--card',str(self.action[0]),'--cell',str(self.action[1]),
                   '--reviewed-ids','7','--reviewed-screen',str(self.reviewed),
                   '--prefix',str(self.root/'terminal')]

    def make_plan(self):
        self.before.write_text(json.dumps(self.raw))
        self.plan=json.loads(json.dumps(plan_file(self.before,limits=FullBufferLimits(4,200,1))))
        self.plan_path.write_text(json.dumps(self.plan))

    def run_main(self):
        with patch.object(sys,'argv',self.args),patch.object(self.module['time'],'sleep'), \
                redirect_stdout(io.StringIO()):
            self.module['main']()

    def test_requires_next_goal_reaching_card_and_exact_plan_before_any_device_access(self):
        state=normalize_snapshot(self.raw);sha=hashlib.sha256(self.before.read_bytes()).hexdigest()
        check=self.module['validate_finish'](state,self.plan,sha,self.action)
        self.assertEqual(check.first_result.snapshot.score,609)
        with self.assertRaises(ValueError):
            self.module['validate_finish'](state,self.plan,'0'*64,self.action)
        self.raw['score']=0;self.make_plan()
        with self.assertRaisesRegex(ValueError,'next goal-reaching'):self.run_main()
        self.device.focused.assert_not_called();self.device.adb.assert_not_called()
        self.assertFalse(list(self.root.glob('terminal-*')))

    def test_one_input_then_visual_pending_without_refresh_claim_or_checkpoint_overwrite(self):
        checkpoint=self.root/'block-stacker-live-checkpoint.json'
        checkpoint.write_bytes(b'actual-full-server-before-terminal')
        self.run_main()
        self.device.adb.assert_called_once()
        audit=json.loads((self.root/'terminal-audit.json').read_bytes())
        self.assertEqual(audit['status'],'input_sent_visual_verification_pending')
        self.assertFalse(audit['win_confirmed'])
        self.assertFalse(audit['full_server_endpoint_confirmed'])
        self.assertEqual(audit['target_centre'],[193,156])
        self.assertEqual(audit['release_point'],[193,182])
        self.assertEqual(audit['command'][-3:-1],['193','182'])
        self.assertEqual(len(audit['screenshots']),2)
        self.assertEqual(checkpoint.read_bytes(),b'actual-full-server-before-terminal')
        for row in audit['screenshots']:
            self.assertEqual(hashlib.sha256((self.root/row['path']).read_bytes()).hexdigest(),row['sha256'])
        with self.assertRaisesRegex(ValueError,'never retry'):self.run_main()
        self.device.adb.assert_called_once()

    def test_input_timeout_persists_uncertainty_and_cannot_retry_the_prefix(self):
        self.device.adb.side_effect=TimeoutError('unknown Android acceptance')
        with self.assertRaises(TimeoutError):self.run_main()
        audit=json.loads((self.root/'terminal-audit.json').read_bytes())
        self.assertEqual(audit['status'],'input_may_have_been_sent')
        self.assertFalse(audit['win_confirmed'])
        self.assertEqual(audit['error_type'],'TimeoutError')
        with self.assertRaisesRegex(ValueError,'never retry'):self.run_main()
        self.device.adb.assert_called_once()

    def test_repeated_unselected_colours_do_not_make_the_unique_source_ambiguous(self):
        self.raw['waits'] += [
            {'id':8,'cellId':0,'layers':[{'colour':3,'count':1}]},
            {'id':9,'cellId':0,'layers':[{'colour':3,'count':2}]},
        ]
        self.make_plan()
        self.assertEqual(self.plan['selected_plan'][0]['action'][0],7)
        self.args[self.args.index('--cell')+1]=str(self.plan['selected_plan'][0]['action'][1])
        index=self.args.index('--reviewed-ids')+2
        self.args[index:index]=['8','9']
        self.run_main()
        self.device.adb.assert_called_once()

    def test_repeated_selected_colour_rejects_before_device_access(self):
        self.raw['waits'].append({'id':8,'cellId':0,'layers':[{'colour':1,'count':10}]})
        self.make_plan()
        action=self.plan['selected_plan'][0]['action']
        self.args[self.args.index('--card')+1]=str(action[0])
        self.args[self.args.index('--cell')+1]=str(action[1])
        index=self.args.index('--reviewed-ids')+2
        self.args[index:index]=['8']
        with self.assertRaisesRegex(ValueError,'Ambiguous terminal source'):self.run_main()
        self.device.focused.assert_not_called();self.device.adb.assert_not_called()

    def test_changed_queue_and_explicit_pause_reject_before_device_or_evidence(self):
        index=self.args.index('--reviewed-ids')+1;self.args[index]='999'
        with self.assertRaisesRegex(ValueError,'exact visible queue'):self.run_main()
        self.args[index]='7'
        stop=self.root/'stop';stop.write_text('pause')
        self.args+=['--stop-file',str(stop)]
        with self.assertRaisesRegex(ValueError,'stop requested'):self.run_main()
        self.device.focused.assert_not_called();self.device.adb.assert_not_called()
        self.assertFalse(list(self.root.glob('terminal-*')))


if __name__=='__main__':unittest.main()
