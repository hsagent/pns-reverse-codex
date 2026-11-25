from __future__ import annotations

import json
import sys

from .core.traffic_json import diagnose_payload_lines


def main() -> int:
    try:
        diagnostics = diagnose_payload_lines(sys.stdin)
    except (ValueError, TypeError) as exc:
        print(json.dumps({"status": "invalid_capture", "error": str(exc)}, ensure_ascii=False))
        return 2
    print(
        json.dumps(
            {"status": "diagnostics", **diagnostics.to_dict()},
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
