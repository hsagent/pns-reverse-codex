from __future__ import annotations

import json
import sys

from .core.blockudoku_capture import find_latest_tetromino_move


def main() -> int:
    try:
        event = find_latest_tetromino_move(sys.stdin)
    except (ValueError, TypeError) as exc:
        print(json.dumps({"status": "invalid_capture", "error": str(exc)}, ensure_ascii=False))
        return 2
    if event is None:
        print(json.dumps({"status": "no_placement"}, ensure_ascii=False))
        return 3
    print(json.dumps({"status": "placement", **event}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
