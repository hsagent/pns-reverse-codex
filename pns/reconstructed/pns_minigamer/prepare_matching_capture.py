from __future__ import annotations

import argparse
import json
from pathlib import Path

from .core.matching_capture import prepare_matching_snapshot


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="prepare-matching-capture")
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args(argv)
    payload = json.loads(args.source.read_text(encoding="utf-8"))
    if payload.get("status") != "cards" or not isinstance(payload.get("cards"), list):
        raise ValueError("Capture does not contain a cards snapshot")
    prepared = prepare_matching_snapshot(payload["cards"])
    if args.destination.exists():
        raise FileExistsError(f"Destination already exists: {args.destination}")
    args.destination.write_text(
        json.dumps(prepared, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(prepared["capture_summary"], ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
