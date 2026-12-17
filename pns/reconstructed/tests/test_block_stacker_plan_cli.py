"""Portable entrypoint only reads a snapshot and searches offline."""
import json
from dataclasses import asdict
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from pns_minigamer.core.block_stacker_full_buffer import FullBufferLimits
from pns_minigamer.core.block_stacker import normalize_snapshot,valid_placements
from pns_minigamer.core.block_stacker_apk_rules import simulate_apk_placement
from pns_minigamer.plan_block_stacker import plan_file


class PlanCliTests(unittest.TestCase):
    def test_full_buffer_export_contains_replayed_endpoints_and_source_identity(self):
        data={'cards':[],'cells':[1,2,3],'score':0,
              'waits':[{'id':1,'cellId':0,'layers':[{'colour':1,'count':1}]}],
              'refreshs':[],'lockScoreCells':{}}
        with TemporaryDirectory() as directory:
            path=Path(directory)/'snapshot.json'
            path.write_text(json.dumps(data),encoding='utf-8')
            result=plan_file(path,limits=FullBufferLimits(4,100,1))
        self.assertTrue(result['full_buffer_consumed'])
        self.assertEqual(len(result['selected_plan']),1)
        self.assertEqual(result['selected_plan'][0]['expected']['score'],0)
        self.assertEqual(len(result['source_sha256']),64)
        self.assertFalse(result['goal_reached_in_model'])
        self.assertFalse(result['game_input_sent'])
        self.assertFalse(result['live_profile_activated'])
        json.dumps(result)

    def test_oversized_input_is_rejected_before_parsing(self):
        with TemporaryDirectory() as directory:
            path=Path(directory)/'too-large.json'
            path.write_bytes(b' '*(1024**2+1))
            with self.assertRaisesRegex(ValueError,'1 MiB'):
                plan_file(path)

    def test_previous_route_requires_the_same_source_and_complete_replay(self):
        data={'cards':[],'cells':[1,2,3],'score':0,
              'waits':[{'id':1,'cellId':0,'layers':[{'colour':1,'count':1}]}],
              'refreshs':[],'lockScoreCells':{}}
        with TemporaryDirectory() as directory:
            path=Path(directory)/'snapshot.json';old=Path(directory)/'previous.json'
            path.write_text(json.dumps(data),encoding='utf-8')
            limits=FullBufferLimits(4,100,1)
            good=plan_file(path,limits=limits)
            old.write_text(json.dumps(good),encoding='utf-8')
            result=plan_file(path,limits=FullBufferLimits(4,1,1),previous_plan=old)
            self.assertEqual(len(result['selected_plan']),1)
            for change in ({'source_sha256':'0'*64},{'selected_plan':[]}):
                old.write_text(json.dumps(good|change),encoding='utf-8')
                with self.subTest(change=change),self.assertRaises(ValueError):
                    plan_file(path,limits=limits,previous_plan=old)

    def test_source_only_overflow_cannot_be_restored_by_retaining_an_old_plan(self):
        data={'cards':[{'id':10+i,'cellId':pos,'layers':[{'colour':1,'count':10}]}
                       for i,pos in enumerate((1,2,3,8,9,10,15,16))],
              'cells':list(range(1,36)),'score':0,
              'waits':[{'id':100,'cellId':0,'layers':[{'colour':7,'count':1}]}],
              'refreshs':[],'lockScoreCells':{}}
        with TemporaryDirectory() as directory:
            path=Path(directory)/'snapshot.json';old=Path(directory)/'old-overflow.json'
            path.write_text(json.dumps(data),encoding='utf-8')
            limits=FullBufferLimits(4,100,1)
            plan=plan_file(path,goal=200,limits=limits)
            self.assertFalse(plan['selected_plan_available'])
            # Preserve the source-derived arithmetic as an old unfiltered
            # candidate. It fully replays mechanically but must not be selected.
            outcome=simulate_apk_placement(normalize_snapshot(data),100,35)
            plan.update(selected_plan_available=True,selected_plan=[
                {'action':[100,35],'score_after':outcome.snapshot.score,
                 'source_steps':list(outcome.source_steps),
                 'unlock_events':[asdict(v) for v in outcome.unlock_events],
                 'expected':outcome.snapshot.to_dict()}],full_buffer_consumed=True,
                goal_reached_in_model=True,terminal_score=206,
                terminal_free_cells=len(valid_placements(outcome.snapshot)))
            old.write_text(json.dumps(plan),encoding='utf-8')
            with self.assertRaisesRegex(ValueError,'overflow'):
                plan_file(path,goal=200,limits=limits,previous_plan=old)

    def test_first_cell_filter_cannot_be_bypassed_by_retaining_a_previous_route(self):
        data={'cards':[],'cells':[1,2,3],'score':0,
              'waits':[{'id':1,'cellId':0,'layers':[{'colour':1,'count':1}]}],
              'refreshs':[],'lockScoreCells':{}}
        with TemporaryDirectory() as directory:
            path=Path(directory)/'snapshot.json';old=Path(directory)/'previous.json'
            path.write_text(json.dumps(data),encoding='utf-8')
            limits=FullBufferLimits(4,100,1)
            original=plan_file(path,limits=limits,first_cells=frozenset({1}))
            old.write_text(json.dumps(original),encoding='utf-8')
            alternate=plan_file(path,limits=limits,previous_plan=old,first_cells=frozenset({2}))
            self.assertEqual(alternate['selected_plan'][0]['action'],[1,2])
            self.assertEqual(alternate['first_cells'],[2])
            self.assertTrue(alternate['full_buffer_consumed'])
            unavailable=plan_file(path,limits=limits,previous_plan=old,first_cells=frozenset())
            self.assertFalse(unavailable['selected_plan_available'])
            self.assertEqual(unavailable['selected_plan'],[])
            self.assertEqual(unavailable['first_cells'],[])
            # An excluded route still has to pass the original identity checks.
            old.write_text(json.dumps(original|{'source_sha256':'0'*64}),encoding='utf-8')
            with self.assertRaises(ValueError):
                plan_file(path,limits=limits,previous_plan=old,first_cells=frozenset())

    def test_exported_selected_plan_stops_at_goal_even_when_known_buffer_continues(self):
        import hashlib
        from pns_minigamer.core.block_stacker_plan_guard import validate_apk_plan
        data={'cards':[],'cells':[1,2,3],'score':599,
              'waits':[{'id':7,'cellId':0,'layers':[{'colour':1,'count':10}]},
                       {'id':8,'cellId':0,'layers':[{'colour':1,'count':10}]}],
              'refreshs':[],'lockScoreCells':{}}
        with TemporaryDirectory() as directory:
            path=Path(directory)/'snapshot.json'
            path.write_text(json.dumps(data),encoding='utf-8')
            result=json.loads(json.dumps(plan_file(path,limits=FullBufferLimits(4,200,1))))
            sha=hashlib.sha256(path.read_bytes()).hexdigest()
            checked=validate_apk_plan(
                normalize_snapshot(data),result,
                source_sha256=sha,action=tuple(result['selected_plan'][0]['action']),
            )
        self.assertEqual(len(result['selected_plan']),1)
        self.assertEqual(checked.terminal.score,609)


if __name__=='__main__':
    unittest.main()
