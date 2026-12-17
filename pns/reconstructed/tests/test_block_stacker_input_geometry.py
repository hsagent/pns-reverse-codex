import unittest

from pns_minigamer.core.block_stacker_input_geometry import hit_cells_for_release


class BlockStackerInputGeometryTests(unittest.TestCase):
    def setUp(self):
        ratio = 650 / 1136
        self.offset = 45 * ratio
        self.distance = 50 * ratio
        self.centres = {9: (140, 186), 11: (140, 306), 24: (260, 246)}

    def test_visible_upper_edge_uniquely_selects_covered_cell(self):
        self.assertEqual(
            hit_cells_for_release((140, 185), self.centres, screen_height=650,
                                  offset_y=self.offset, check_distance=self.distance),
            (9,),
        )

    def test_release_outside_strict_source_radius_selects_nothing(self):
        self.assertEqual(
            hit_cells_for_release((140, 183), self.centres, screen_height=650,
                                  offset_y=self.offset, check_distance=self.distance),
            (),
        )

    def test_ambiguous_overlapping_targets_are_preserved_for_guard_to_reject(self):
        centres = {9: (140, 186), 10: (150, 186)}
        self.assertEqual(
            hit_cells_for_release((140, 190), centres, screen_height=650,
                                  offset_y=self.offset, check_distance=self.distance),
            (9, 10),
        )

    def test_invalid_calibration_fails_closed(self):
        with self.assertRaises(ValueError):
            hit_cells_for_release((140, 185), self.centres, screen_height=0,
                                  offset_y=self.offset, check_distance=self.distance)


if __name__ == '__main__':
    unittest.main()
