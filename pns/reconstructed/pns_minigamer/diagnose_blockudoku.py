from __future__ import annotations

import json
import sys

from .core.blockudoku_capture import diagnose_blockudoku_lines


def main() -> int:
    try:
        diagnostics = diagnose_blockudoku_lines(sys.stdin)
    except (ValueError, TypeError) as exc:
        print(json.dumps({"status": "invalid_capture", "error": str(exc)}, ensure_ascii=False))
        return 2
    print(json.dumps({"status": "blockudoku_schema", **diagnostics}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
