from __future__ import annotations

import json
import sys

from .core.blockudoku_capture import trace_blockudoku_events


def main() -> int:
    """Читает TShark TSV из stdin и печатает только очищенную последовательность событий."""
    try:
        trace = trace_blockudoku_events(sys.stdin)
    except (ValueError, TypeError) as exc:
        print(json.dumps({"status": "invalid_capture", "error": str(exc)}, ensure_ascii=False))
        return 2
    print(json.dumps({"status": "event_trace", "events": trace}, ensure_ascii=False, indent=2))
    return 0 if trace else 3


if __name__ == "__main__":
    raise SystemExit(main())
