from __future__ import annotations

CARD_RANK: dict[int, str] = {
    1: "A",
    2: "2",
    3: "3",
    4: "4",
    5: "5",
    6: "6",
    7: "7",
    8: "8",
    9: "9",
    10: "10",
    11: "J",
    12: "Q",
    13: "K",
    999: "JOK",
}

# Authoritative APK suit mapping from MiniSolitaireMasterData:GetCardName:
# colour 1 = pic_jlds_fangkuai (♦), 2 = pic_jlds_meihua (♣),
# colour 3 = pic_jlds_hongtao (♥), 4 = pic_jlds_heitao (♠), 0 = wild/special.
SUIT_INFO: dict[int, tuple[str, tuple[int, int, int]]] = {
    1: ("diamonds", (216, 42, 52)),
    2: ("clubs", (32, 38, 48)),
    3: ("hearts", (216, 42, 52)),
    4: ("spades", (32, 38, 48)),
    0: ("joker", (150, 50, 200)),
}

SUIT_SYMBOL: dict[int, str] = {
    1: "♦",
    2: "♣",
    3: "♥",
    4: "♠",
    0: "★",
}

# Authoritative APK SolitaireMasterCard_table.lua bonus add-card effects (type == 3).
BONUS_ADD_CARD_EFFECTS: dict[int, int] = {
    920: 2,  # "-3|-3"
    930: 3,  # "-3|-3|-3"
    931: 3,  # "-1|-1|-1"
    932: 3,  # "-2|-2|-2"
    933: 3,
    934: 3,
    935: 3,
    951: 1,
    991: 1,  # "-3"
    992: 2,  # "-3|-3"
}

# Authoritative APK SolitaireMasterReward.lua (id -> (condition, reward_card_base_id)).
# Default metatable values in APK: condition = 5, cardId = 931.
DEFAULT_STREAK_CONDITION = 5
DEFAULT_STREAK_REWARD_CARD_ID = 931
SOLITAIRE_REWARD_TABLE: dict[int, tuple[int, int]] = {
    1: (6, 999),
    2: (5, 931),
    3: (5, 932),
    4: (5, 933),
    5: (5, 934),
    6: (5, 935),
    7: (6, 951),
    20: (4, 920),
    30: (5, 930),
    31: (5, 931),
    32: (5, 932),
    91: (5, 991),
    92: (5, 992),
    99: (6, 999),
}

# Authoritative APK board geometry (MiniSolitaireMasterData.lua):
# Pos.x = BeginPos.x + 51 * x, Pos.y = BeginPos.y - 68 * y.
APK_CARD_HALF_WIDTH = 51.0
APK_CARD_HALF_HEIGHT = 68.0

BG_COLOR = (15, 80, 40)
CARD_FACE_COLOR = (255, 255, 255)
CARD_BACK_COLOR = (70, 50, 120)
CARD_BACK_PATTERN = (90, 65, 150)
CARD_BORDER_COLOR = (180, 180, 180)
CARD_SHADOW_COLOR = (0, 0, 0, 60)
HIGHLIGHT_OPERABLE = (255, 215, 0)
HIGHLIGHT_ACTIVE = (100, 255, 100)
HIGHLIGHT_BEST = (0, 255, 120)
CARD_WIDTH = 70
CARD_HEIGHT = 100
CARD_RADIUS = 8
CARD_GAP_X = 8
CARD_GAP_Y = 8
FLOOR_OFFSET_X = 4
FLOOR_OFFSET_Y = 4
WINDOW_WIDTH = 900
WINDOW_HEIGHT = 750
FPS = 30


def get_card_rank_index(base_id: int) -> int:
    """Возвращает индекс ранга 1..13 для APK cardBaseId (1..13 или 101..413), иначе 0."""
    if 1 <= base_id <= 13:
        return base_id
    if 101 <= base_id <= 413:
        suit = base_id // 100
        idx = base_id % 100
        if 1 <= suit <= 4 and 1 <= idx <= 13:
            return idx
    return 0


def infer_card_colour(base_id: int, raw_colour: int = 0) -> int:
    if raw_colour in (1, 2, 3, 4):
        return raw_colour
    if 101 <= base_id <= 413:
        suit = base_id // 100
        if 1 <= suit <= 4 and 1 <= (base_id % 100) <= 13:
            return suit
    return 0


def infer_card_type(base_id: int, raw_card_type: int = 1) -> int:
    if raw_card_type in (2, 3):
        return raw_card_type
    if base_id == 999:
        return 2
    if base_id in BONUS_ADD_CARD_EFFECTS or 900 <= base_id < 999:
        return 3
    return 1


def get_bonus_card_add_count(base_id: int) -> int:
    return BONUS_ADD_CARD_EFFECTS.get(base_id, 1 if 900 <= base_id < 999 else 0)


def get_streak_condition(reward_id: int) -> int:
    if reward_id <= 0:
        return 0
    entry = SOLITAIRE_REWARD_TABLE.get(reward_id)
    return entry[0] if entry is not None else DEFAULT_STREAK_CONDITION


def get_streak_reward_card_id(reward_id: int) -> int:
    if reward_id <= 0:
        return 0
    entry = SOLITAIRE_REWARD_TABLE.get(reward_id)
    return entry[1] if entry is not None else DEFAULT_STREAK_REWARD_CARD_ID
