from __future__ import annotations

import json
import sys

from .core.blockudoku_capture import find_latest_blockudoku_state


def main() -> int:
    try:
        state = find_latest_blockudoku_state(sys.stdin)
    except (ValueError, TypeError) as exc:
        print(json.dumps({"status": "invalid_capture", "error": str(exc)}, ensure_ascii=False))
        return 2
    if state is None:
        print(json.dumps({"status": "no_blockudoku_state"}, ensure_ascii=False))
        return 3
    print(json.dumps({"status": "blockudoku_state", **state}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
