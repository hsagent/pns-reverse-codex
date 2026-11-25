from __future__ import annotations

import json
import sys
from collections.abc import Iterable

from .core.traffic_json import TcpJsonAssembler, parse_tshark_payload_line


def find_cards(lines: Iterable[str]) -> tuple[dict[str, object], ...] | None:
    assembler = TcpJsonAssembler()
    latest: tuple[dict[str, object], ...] | None = None
    for raw_line in lines:
        if not raw_line.strip():
            continue
        cards = assembler.add_record(parse_tshark_payload_line(raw_line))
        if cards is not None:
            latest = cards
    return latest


def main() -> int:
    try:
        cards = find_cards(sys.stdin)
    except (ValueError, TypeError) as exc:
        print(json.dumps({"status": "invalid_capture", "error": str(exc)}, ensure_ascii=False))
        return 2
    if cards is None:
        print(json.dumps({"status": "no_cards"}, ensure_ascii=False))
        return 3
    print(
        json.dumps(
            {"status": "cards", "count": len(cards), "cards": cards},
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
