"""Reviewed screen-coordinate hit testing for the Block Stacker card board."""
from __future__ import annotations

import math
from collections.abc import Mapping


def hit_cells_for_release(
    release_point: tuple[int, int],
    centres: Mapping[int, tuple[int, int]],
    *,
    screen_height: int,
    offset_y: float,
    check_distance: float,
) -> tuple[int, ...]:
    """Return eligible cell centres hit by a calibrated drag release.

    Coordinates use the top-left origin of the captured/device screenshot.
    The game converts the pointer to a bottom-left-origin screen coordinate,
    adds its positive ``offset_y``, then compares it with each cell centre.
    In screenshot coordinates this is equivalent to subtracting ``offset_y``
    from the release y value.  The game uses a strict distance comparison.
    """
    if (not isinstance(release_point, tuple) or len(release_point) != 2
            or any(type(value) is not int for value in release_point)):
        raise ValueError('Release point must be an integer coordinate pair')
    if (type(screen_height) is not int or screen_height <= 0
            or not math.isfinite(offset_y) or offset_y < 0
            or not math.isfinite(check_distance) or check_distance <= 0):
        raise ValueError('Invalid screen hit-test calibration')
    input_screen = (release_point[0], screen_height - release_point[1] + offset_y)
    hits = []
    for cell_id, centre in centres.items():
        if (type(cell_id) is not int or not isinstance(centre, tuple)
                or len(centre) != 2 or any(type(value) is not int for value in centre)):
            raise ValueError('Invalid cell centre')
        centre_screen = (centre[0], screen_height - centre[1])
        if math.dist(input_screen, centre_screen) < check_distance:
            hits.append(cell_id)
    return tuple(hits)
