from __future__ import annotations

from dataclasses import dataclass
import hashlib
import re
import sys
from typing import Mapping, Sequence


DEFAULT_BOXES_SORT = "1,2,3,4|5,6,7,8,9|10,11,12,13,14"
DEFAULT_SORT_TYPE = 4


@dataclass(frozen=True, slots=True)
class ClientLayout:
    """APK TidyMasterBoxesSort layout descriptor."""

    layout_id: int
    sort_type: int
    boxes_sort: str
    rows: tuple[tuple[tuple[int, ...], ...], ...]

    @property
    def box_numbers(self) -> tuple[int, ...]:
        return tuple(
            box_num
            for row in self.rows
            for group in row
            for box_num in group
        )

    @property
    def box_count(self) -> int:
        return len(self.box_numbers)


def parse_boxes_sort(boxes_sort: str) -> tuple[tuple[tuple[int, ...], ...], ...]:
    text = boxes_sort.strip()
    if not text:
        raise ValueError("boxes_sort cannot be empty")
    rows: list[tuple[tuple[int, ...], ...]] = []
    seen: set[int] = set()
    for raw_row in text.split("|"):
        row_part = raw_row.strip()
        if not row_part:
            continue
        groups: list[tuple[int, ...]] = []
        for raw_group in row_part.split(","):
            group_part = raw_group.strip()
            if not group_part:
                continue
            nums: list[int] = []
            for token in group_part.split("_"):
                val = int(token.strip())
                if val <= 0 or val in seen:
                    raise ValueError(f"Invalid or duplicate box number {val} in {boxes_sort!r}")
                seen.add(val)
                nums.append(val)
            groups.append(tuple(nums))
        if groups:
            rows.append(tuple(groups))
    if not rows:
        raise ValueError(f"No rows parsed from {boxes_sort!r}")
    return tuple(rows)


# Authoritative 75-entry APK TidyMasterBoxesSort table (with __default_values applied)
_RAW_BOXES_SORT_TABLE: tuple[tuple[int, int, str], ...] = (
    (1, 999, "1,2,3"),
    (101, 1, "1,2,3|4,5,6"),
    (102, 1, "1,2|3,4|5,6"),
    (103, 1, "1,2,3|4,5,6"),
    (201, 2, "1,2,3|4,5,6|7,8,9"),
    (202, 2, "1_2,3|4,5_6|7,8,9"),
    (203, 2, "1,2,3|4_5_6|7,8,9"),
    (301, 3, "1,2,3|4,5,6|7,8_9,10"),
    (302, 3, "1,2,3|4,5_6,7|8,9,10"),
    (303, 3, "1,2_3,4|5,6,7|8,9,10"),
    (401, 4, "1_2,3,4_5|6,7,8|9,10,11"),
    (402, 4, "1,2,3,4|5,6_7,8|9,10,11"),
    (403, 4, "1_2,3_4|5,6,7|8_9,10_11"),
    (404, 4, "1,2,3|4_5,6_7|8,9_10,11"),
    (405, 4, "1,2,3|4,5_6,7|8_9,10_11"),
    (501, 5, "1,2,3|4_5,6_7|8,9,10,11"),
    (502, 5, "1_2,3_4|5,6,7|8_9,10_11"),
    (503, 5, "1,2,3,4|5,6_7,8|9,10,11"),
    (504, 5, "1_2,3_4|5,6_7,8|9,10,11"),
    (505, 5, "1,2,3|4,5,6,7|8,9,10,11"),
    (601, 6, "1,2,3,4|5,6_7,8|9_10,11_12"),
    (602, 6, "1,2_3,4|5_6,7_8|9,10_11,12"),
    (603, 6, "1,2,3|4,5,6,7|8,9_10_11,12"),
    (604, 6, "1_2,3_4|5_6,7_8|9_10,11_12"),
    (605, 6, "1,2,3|4,5_6,7|8_9,10,11_12"),
    (701, 7, "1,2_3,4|5,6_7,8|9,10_11,12"),
    (702, 7, "1_2,3_4|5_6,7,8|9,10_11,12"),
    (703, 7, "1,2,3|4,5_6_7,8|9,10_11,12"),
    (704, 7, "1,2,3|4,5,6,7|8,9,10,11,12"),
    (705, 7, "1,2,3|4,5_6,7|8_9,10,11_12"),
    (801, 8, "1,2,3,4|5,6_7,8|9,10_11_12,13"),
    (802, 8, "1,2_3,4|5_6,7_8|9_10,11,12_13"),
    (803, 8, "1,2,3,4|5_6,7_8|9,10_11_12,13"),
    (804, 8, "1,2,3|4,5_6_7,8|9_10,11,12_13"),
    (805, 8, "1,2,3|4_5,6,7_8|9_10,11,12_13"),
    (901, 9, "1,2,3,4|5_6,7,8_9|10,11_12_13,14"),
    (902, 9, DEFAULT_BOXES_SORT),
    (903, 9, "1,2_3_4,5|6_7,8,9_10|11,12,13,14"),
    (904, 9, "1_2,3,4_5|6,7_8_9,10|11,12_13,14"),
    (905, 9, "1,2,3,4|5,6_7_8,9|10,11_12,13,14"),
    (1001, 10, "1,2,3,4|5_6,7,8_9|10,11_12_13,14"),
    (1002, 10, "1_2,3,4_5|6_7,8,9_10|11,12_13,14"),
    (1003, 10, "1_2,3,4_5|6,7_8_9,10|11,12_13,14"),
    (1004, 10, "1,2,3|4,5_6_7,8|9_10_11,12_13_14"),
    (1005, 10, "1,2_3_4,5|6_7,8_9|10_11,12,13_14"),
    (1101, 11, "1,2_3_4,5|6_7,8,9_10|11,12,13,14,15"),
    (1102, 11, "1_2,3,4_5|6,7_8_9,10|11_12,13,14_15"),
    (1103, 11, "1,2,3,4,5|6,7,8,9,10|11,12,13,14,15"),
    (1104, 11, "1,2_3,4|5_6,7,8_9|10_11_12,13_14_15"),
    (1105, 11, "1,2,3,4|5,6_7_8,9|10_11_12,13_14_15"),
    (1201, 12, "1,2_3_4,5|6_7,8,9_10|11,12,13,14"),
    (1202, 12, "1,2,3,4|5_6,7,8_9|10,11_12_13,14"),
    (1203, 12, "1,2,3,4|5,6,7,8,9|10,11_12_13,14"),
    (1204, 12, "1,2,3|4_5,6,7_8|9_10_11,12_13_14"),
    (1205, 12, "1,2_3_4,5|6_7,8_9|10_11,12,13_14"),
    (1301, 13, DEFAULT_BOXES_SORT),
    (1302, 13, "1_2,3,4_5|6,7_8_9,10|11,12_13,14"),
    (1303, 13, "1_2,3,4_5|6_7,8,9_10|11_12,13_14"),
    (1304, 13, "1,2,3|4,5,6,7,8|9_10_11,12_13_14"),
    (1305, 13, "1_2,3_4|5,6_7_8,9|10_11,12,13_14"),
    (1401, 14, "1,2_3_4,5|6_7,8,9_10|11,12,13,14"),
    (1402, 14, "1_2,3_4|5,6_7_8,9|10_11,12,13_14"),
    (1403, 14, "1,2,3|4_5,6,7_8|9_10_11,12_13_14"),
    (1404, 14, "1,2,3|4,5_6_7,8|9_10_11,12_13_14"),
    (1405, 14, DEFAULT_BOXES_SORT),
    (1501, 15, "1,2_3,4|5,6_7_8,9|10_11,12,13_14"),
    (1502, 15, "1_2,3_4|5_6,7,8_9|10_11,12,13_14"),
    (1503, 15, "1,2,3|4,5_6_7,8|9_10_11,12_13_14"),
    (1504, 15, "1,2_3_4,5|6_7,8_9|10_11,12,13_14"),
    (1505, 15, "1_2,3,4_5|6,7_8,9|10,11_12_13,14"),
    (1601, 16, "1,2,3|4_5,6,7_8|9_10_11,12_13_14"),
    (1602, 16, "1,2,3|4_5_6,7_8_9|10,11_12_13,14"),
    (1603, 16, "1_2,3_4|5,6_7_8,9|10_11,12,13_14"),
    (1604, 16, "1_2,3_4|5_6_7,8_9_10|11,12,13,14"),
    (1605, 16, "1_2,3,4_5|6,7_8_9,10|11_12,13_14"),
)

# Authoritative 49-entry APK TidyMasterPass table (passId -> boxexSortType)
PASS_TO_SORT_TYPE: dict[int, int] = {
    1: 1,
    2: 2,
    3: 3,
    4: 4,
    5: 5,
    6: 6,
    7: 7,
    8: 8,
    9: 9,
    10: 11,
    11: 13,
    12: 10,
    13: 12,
    14: 14,
    15: 16,
    16: 15,
    999: 999,
    2001: 1,
    2002: 2,
    2003: 3,
    2004: 4,
    2005: 5,
    2006: 6,
    2007: 7,
    2008: 8,
    2009: 9,
    2010: 10,
    2011: 11,
    2012: 12,
    2013: 13,
    2014: 14,
    2015: 15,
    2016: 16,
    2999: 999,
    9901: 1,
    9902: 2,
    9903: 3,
    9904: 4,
    9905: 5,
    9906: 6,
    9907: 7,
    9908: 8,
    9909: 9,
    9910: 10,
    9911: 11,
    9912: 12,
    9913: 13,
    9914: 14,
    9915: 15,
}

PREFERRED_LAYOUT_IDS: dict[int, int] = {5: 504}

CLIENT_LAYOUTS: tuple[ClientLayout, ...] = tuple(
    ClientLayout(
        layout_id=layout_id,
        sort_type=sort_type,
        boxes_sort=boxes_sort,
        rows=parse_boxes_sort(boxes_sort),
    )
    for layout_id, sort_type, boxes_sort in _RAW_BOXES_SORT_TABLE
)

_LAYOUT_BY_ID: dict[int, ClientLayout] = {
    layout.layout_id: layout for layout in CLIENT_LAYOUTS
}
_LAYOUTS_BY_SORT_TYPE: dict[int, tuple[ClientLayout, ...]] = {}
for _sort_type in sorted({layout.sort_type for layout in CLIENT_LAYOUTS}):
    _LAYOUTS_BY_SORT_TYPE[_sort_type] = tuple(
        layout for layout in CLIENT_LAYOUTS if layout.sort_type == _sort_type
    )


def layout_by_id(layout_id: int | None) -> ClientLayout | None:
    if layout_id is None:
        return None
    return _LAYOUT_BY_ID.get(int(layout_id))


def layouts_for_sort_type(sort_type: int) -> tuple[ClientLayout, ...]:
    return _LAYOUTS_BY_SORT_TYPE.get(int(sort_type), ())


def sort_type_for_pass_id(pass_id: int | None) -> int | None:
    if pass_id is None or type(pass_id) is not int or pass_id <= 0:
        return None
    if pass_id in PASS_TO_SORT_TYPE:
        return PASS_TO_SORT_TYPE[pass_id]
    if pass_id % 1000 == 999:
        return 999
    if pass_id >= 1000:
        rem = pass_id % 100
        if 1 <= rem <= 16:
            return rem
    return None


def infer_sort_type_from_raw(raw: Mapping[str, object]) -> int | None:
    for key in ("boxexSortType", "boxesSortType", "sort_type", "sortType"):
        val = raw.get(key)
        if type(val) is int and val > 0:
            return val
    pass_id = raw.get("passId", raw.get("pass_id"))
    if type(pass_id) is int:
        return sort_type_for_pass_id(pass_id)
    return None


def auto_layout_for_boxes(box_nums: Sequence[int]) -> ClientLayout:
    ordered = tuple(sorted({int(num) for num in box_nums if int(num) > 0}))
    if not ordered:
        ordered = (1, 2, 3)
    count = len(ordered)
    if count <= 4:
        chunks = [ordered]
    elif count <= 8:
        mid = (count + 1) // 2
        chunks = [ordered[:mid], ordered[mid:]]
    else:
        r1 = count // 3
        r2 = (count - r1) // 2
        chunks = [ordered[:r1], ordered[r1 : r1 + r2], ordered[r1 + r2 :]]
    boxes_sort = "|".join(",".join(str(n) for n in chunk) for chunk in chunks if chunk)
    return ClientLayout(
        layout_id=0,
        sort_type=0,
        boxes_sort=boxes_sort,
        rows=parse_boxes_sort(boxes_sort),
    )


def resolve_client_layout(
    box_nums: Sequence[int],
    *,
    pass_id: int | None = None,
    sort_type: int | None = None,
    layout_id: int | None = None,
) -> ClientLayout:
    wanted_set = {int(num) for num in box_nums if int(num) > 0}
    if not wanted_set:
        explicit = layout_by_id(layout_id)
        return explicit if explicit is not None else auto_layout_for_boxes(())

    explicit = layout_by_id(layout_id)
    if explicit is not None and wanted_set.issubset(explicit.box_numbers):
        return explicit

    inferred_sort = sort_type if sort_type is not None else sort_type_for_pass_id(pass_id)
    if inferred_sort is not None:
        preferred_id = PREFERRED_LAYOUT_IDS.get(inferred_sort)
        preferred = layout_by_id(preferred_id)
        if preferred is not None and set(preferred.box_numbers) == wanted_set:
            return preferred
        candidates = layouts_for_sort_type(inferred_sort)
        for cand in candidates:
            if set(cand.box_numbers) == wanted_set:
                return cand
        for cand in candidates:
            if wanted_set.issubset(cand.box_numbers):
                return cand

    for cand in CLIENT_LAYOUTS:
        if set(cand.box_numbers) == wanted_set:
            preferred_id = PREFERRED_LAYOUT_IDS.get(cand.sort_type)
            preferred = layout_by_id(preferred_id)
            if preferred is not None and set(preferred.box_numbers) == wanted_set:
                return preferred
            return cand

    return auto_layout_for_boxes(sorted(wanted_set))


def candidate_layouts_for_boxes(
    box_nums: Sequence[int],
    *,
    pass_id: int | None = None,
    sort_type: int | None = None,
) -> tuple[ClientLayout, ...]:
    """Returns candidate APK layouts compatible with the given box numbers."""
    wanted_set = {int(num) for num in box_nums if int(num) > 0}
    inferred_sort = sort_type if sort_type is not None else sort_type_for_pass_id(pass_id)
    out: list[ClientLayout] = []
    seen_ids: set[int] = set()

    if inferred_sort is not None:
        for cand in layouts_for_sort_type(inferred_sort):
            if not wanted_set or wanted_set.issubset(cand.box_numbers):
                out.append(cand)
                seen_ids.add(cand.layout_id)

    if not out and wanted_set:
        for cand in CLIENT_LAYOUTS:
            if set(cand.box_numbers) == wanted_set and cand.layout_id not in seen_ids:
                out.append(cand)
                seen_ids.add(cand.layout_id)
    return tuple(out)


_PLAYERPREFS_BOXES_SORT_RE = re.compile(r"^\d+MiniTidyMaster(\d+)BoxesSort_h\d+$")
_GAMES37_PLAYERPREFS_SUBKEYS: tuple[str, ...] = (
    r"Software\games37\Puzzles & Survival",
    r"Software\games37\Puzzles & Conquest",
    r"Software\games37\Puzzles _ Survival",
)


def battle_layout_digest(battle_id: int | None) -> str | None:
    """Computes an irreversible SHA-256 digest for matching local Unity PlayerPrefs without retaining holderId."""
    if battle_id is None or type(battle_id) is not int or battle_id <= 0:
        return None
    return hashlib.sha256(f"tidy_boxes_sort:{battle_id}".encode("ascii")).hexdigest()


def lookup_local_boxes_sort_layout_by_digest(
    battle_digest: str | None,
    *,
    registry_entries: Sequence[tuple[str, object]] | None = None,
) -> int | None:
    """Read-only lookup of Unity's locally persisted TidyMasterBoxesSort ID on Windows PC client."""
    if not battle_digest:
        return None

    def _match_entries(entries: Sequence[tuple[str, object]]) -> int | None:
        for name, raw_val in entries:
            m = _PLAYERPREFS_BOXES_SORT_RE.match(name)
            if not m:
                continue
            cand_digest = hashlib.sha256(
                f"tidy_boxes_sort:{m.group(1)}".encode("ascii")
            ).hexdigest()
            if cand_digest != battle_digest:
                continue
            if isinstance(raw_val, bytes):
                txt = raw_val.decode("utf-8", errors="ignore").rstrip("\x00").strip()
            else:
                txt = str(raw_val).rstrip("\x00").strip()
            if txt.isdigit():
                lid = int(txt)
                if layout_by_id(lid) is not None:
                    return lid
        return None

    if registry_entries is not None:
        return _match_entries(registry_entries)

    if sys.platform != "win32":
        return None

    try:
        import winreg
    except ImportError:
        return None

    for subkey in _GAMES37_PLAYERPREFS_SUBKEYS:
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, subkey, 0, winreg.KEY_READ) as key:
                entries: list[tuple[str, object]] = []
                idx = 0
                while True:
                    try:
                        v_name, v_val, _ = winreg.EnumValue(key, idx)
                        idx += 1
                    except OSError:
                        break
                    if "MiniTidyMaster" in v_name and "BoxesSort" in v_name:
                        entries.append((v_name, v_val))
                matched = _match_entries(entries)
                if matched is not None:
                    return matched
        except OSError:
            continue
    return None


def lookup_local_boxes_sort_layout_id(battle_id: int | None) -> int | None:
    """Read-only lookup of Unity's TidyMasterBoxesSort ID for an in-memory battle_id."""
    return lookup_local_boxes_sort_layout_by_digest(battle_layout_digest(battle_id))
