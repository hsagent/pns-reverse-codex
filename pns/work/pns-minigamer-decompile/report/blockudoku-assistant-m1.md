# Укладчик блоков assistant M1

Дата: 2026-11-14. Matching Master milestone remains frozen and unchanged.

## Implemented

- 9×9 dynamic board; no fixed field templates.
- Recovered shape catalog IDs `1–63` and `111`.
- Special wire IDs `911/913/955` normalize to `11/13/55`.
- Three unique local slots map to recovered shape cells.
- Bounded TCP chunk reassembly and JSON/JSON-in-JSON/nested result traversal.
- Full-state versus pieces-only distinction with last authoritative board retention.
- Sanitised schema excludes auth/session/envelope/endpoint fields.
- User-controlled XY/RC axis selector; orientation is never guessed.
- PySide6 graphical 9×9 board, 3×3 borders, three piece previews and current manual placement highlight.
- Previous/Next locally replays line/column/3×3 clearing; no game control or packet transmission.
- Explicit 15-second passive sniffer button; no raw PCAP.

## Live validation status

Two narrow captures on the confirmed game.exe TCP 8013 flow did not contain `blockMap` or `blockBaseDtoMap`. Safe schema diagnostics observed an unrelated `result/content` object with task/score fields. Port/filter were not broadened and no state was fabricated.

The GUI can be used with manual JSON immediately. Network integration remains pending until the game emits a sanitised full_state; then the user compares XY/RC visual orientation before enabling the solver.

Validation: `80/80` tests passed, including dynamic axis mapping, shape catalog, split TCP JSON, pieces-only board retention, offscreen visual assistant and capture-not-auto-started checks.
