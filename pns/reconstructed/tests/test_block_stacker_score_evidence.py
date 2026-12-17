"""Bonus identification, including ambiguity and confounded observation rejection."""
from dataclasses import replace
import json
from pathlib import Path
import unittest

from pns_minigamer.core.block_stacker import BlockStackerSnapshot,StackCard,StackLayer,normalize_snapshot
from pns_minigamer.core.block_stacker_score import ScoreConfig
from pns_minigamer.core.block_stacker_solver import UnsupportedSimulationError
from pns_minigamer.core.block_stacker_score_evidence import derive_combo_evidence


def card(identifier,cell,colour,count):
    return StackCard(identifier,cell,(StackLayer(colour,count),))


class ComboEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.config=ScoreConfig(1,1,((1,6),))
        self.before=BlockStackerSnapshot(cards=(card(1,1,1,10),card(2,8,6,10),card(3,15,8,10)),
            cells=(1,8,15,29),score=10,waits=(card(4,0,4,1),),refreshs=(),lock_score_cells=())
        # Hypothetical independent observation used to test algebra only.
        # It is not evidence that the actual game awards bonus18.
        self.after=replace(self.before,cards=(card(4,29,4,1),),score=58,waits=())

    def infer(self,before=None,after=None,config=None):
        return derive_combo_evidence(self.before if before is None else before,4,29,
            self.after if after is None else after,known_config=self.config if config is None else config)

    def test_exactly_one_new_entry_is_isolated_from_observed_delta(self):
        saved=self.before.to_dict()
        evidence=self.infer()
        self.assertEqual((evidence.burns_count,evidence.base_score,evidence.cumulative_bonus),(3,30,18))
        self.assertEqual(evidence.additional_entry,(2,12))
        self.assertEqual(evidence.status,'one_additional_entry_identified')
        self.assertEqual(self.before.to_dict(),saved)

    def test_skipping_a_bonus_entry_does_not_invent_a_table(self):
        evidence=self.infer(config=ScoreConfig(1,1,()))
        self.assertEqual(evidence.status,'aggregate_only_missing_intermediate_entries')
        self.assertIsNone(evidence.additional_entry)
        self.assertEqual(evidence.cumulative_bonus,18)

    def test_repeated_cumulative_bonus_can_identify_a_zero_entry(self):
        self.assertEqual(self.infer(after=replace(self.after,score=46)).additional_entry,(2,0))

    def test_wrong_board_queue_or_score_is_not_accepted_as_bonus_evidence(self):
        for after in (replace(self.after,cards=(card(4,29,4,2),)),
                      replace(self.after,waits=self.before.waits),replace(self.after,score=39),
                      replace(self.after,score=45),replace(self.after,score_exact=False)):
            with self.subTest(after=after),self.assertRaises(UnsupportedSimulationError):
                self.infer(after=after)

    def test_unlock_crossing_is_not_attributed_to_an_unknown_combo(self):
        with self.assertRaisesRegex(UnsupportedSimulationError,'Unlock crossing'):
            self.infer(before=replace(self.before,lock_score_cards=((99,50),)))

    def test_sparse_prefix_is_not_silently_completed(self):
        with self.assertRaises(ValueError):
            self.infer(config=ScoreConfig(1,1,((2,18),)))

    def test_independent_new_round_single_burn_endpoints_confirm_zero_bonus(self):
        root=Path(__file__).parent/'fixtures'
        state=normalize_snapshot(json.loads((root/'block_stacker_new_round0_buffer18.json').read_text())['snapshot'])
        trace=json.loads((root/'block_stacker_new_round18_confirmed.json').read_text())
        seen=[]
        for row in trace['checkpoints']:
            after=normalize_snapshot(row['after'])
            evidence=derive_combo_evidence(state,*row['action'],after,known_config=self.config,
                                          recheck_exposed_donors=True)
            self.assertEqual(evidence.status,'known_prefix_confirmed')
            if evidence.burns_count:
                seen.append(evidence.observed_score_delta)
                self.assertEqual(evidence.cumulative_bonus,0)
            state=after
        self.assertEqual(seen,[14,17])


if __name__=='__main__':
    unittest.main()
