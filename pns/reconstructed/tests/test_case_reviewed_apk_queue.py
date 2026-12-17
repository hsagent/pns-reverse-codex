"""Reviewed-queue scope is fixed before the guarded per-card subprocess."""
from dataclasses import replace
from pathlib import Path
import runpy
import unittest

from pns_minigamer.core.block_stacker import BlockStackerSnapshot,StackCard,StackLayer

HERE=Path(__file__).resolve().parents[2]/'work/pns-minigamer-decompile/notes/native-analysis'
source=runpy.run_path(str(HERE/'run_reviewed_apk_queue.py'))['reviewed_source']


class ReviewedQueueTests(unittest.TestCase):
    def setUp(self):
        cards=tuple(StackCard(i,0,(StackLayer(i,2),)) for i in (1,2,3))
        self.state=BlockStackerSnapshot((),(1,2,3),0,cards,(),())
        self.reviewed={c.card_id:c for c in cards}

    def test_only_reviewed_remaining_cards_compact_into_known_slots(self):
        self.assertEqual(source(self.state,self.reviewed,3),(291,542))
        current=replace(self.state,waits=(self.state.waits[1],self.state.waits[2]))
        self.assertEqual(source(current,self.reviewed,2),(108,542))
        self.assertEqual(source(current,self.reviewed,3),(200,542))

    def test_unseen_refill_changed_layers_and_duplicate_hues_stop(self):
        new=StackCard(4,0,(StackLayer(4,2),))
        changed=replace(self.state.waits[0],layers=(StackLayer(1,3),))
        for current in (replace(self.state,waits=(new,)),
                        replace(self.state,waits=(changed,)),replace(self.state,waits=())):
            with self.subTest(current=current),self.assertRaises(ValueError):
                source(current,self.reviewed,current.waits[0].card_id if current.waits else 1)
        duplicate=replace(self.state.waits[1],layers=self.state.waits[0].layers)
        reviewed={1:self.state.waits[0],2:duplicate}
        with self.assertRaisesRegex(ValueError,'Duplicate top'):
            source(replace(self.state,waits=tuple(reviewed.values())),reviewed,1)


if __name__=='__main__':unittest.main()
