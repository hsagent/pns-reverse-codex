from __future__ import annotations

import json
import sys

from .core.blockudoku_capture import trace_tetromino_interactions


def main() -> int:
    """Печатает только очищенную последовательность placement/slot events из stdin."""
    try:
        trace = trace_tetromino_interactions(sys.stdin)
    except (ValueError, TypeError) as exc:
        print(json.dumps({"status": "invalid_capture", "error": str(exc)}, ensure_ascii=False))
        return 2
    print(json.dumps({"status": "interaction_trace", "events": trace}, ensure_ascii=False, indent=2))
    return 0 if trace else 3


if __name__ == "__main__":
    raise SystemExit(main())
