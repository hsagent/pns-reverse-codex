# Tetromino Master no-redraw diagnosis

Дата: 2026-11-14. Matching Master remains unchanged.

## Finding

The saved `blockudoku_latest.json` did not change after the user's attempt. At inspection time no capture process was active. A separate exact LDPlayer continuous diagnostic then confirmed the complete owned tree remained running:

```text
tracked shell -> capture host -> TShark -> dumpcap
```

Stopping the tracked root removed all descendants. This confirms Job-host and Ethernet 3 startup behavior.

## Why the board stayed old

The GUI showed packet count growth but zero parsed game events. Packet activity alone is not a Tetromino state. The board changes only after a complete sanitised event containing `blockMap`/`blockBaseDtoMap` is parsed. A bounded diagnostic window received no such event.

## Fixes

- The incremental parser now accepts a bounded binary prefix containing punctuation before the first complete JSON root, matching recovered scan behavior.
- The original 4096-byte prefix and frame/flow/aggregate limits remain enforced.
- GUI separately displays packet and game-event counters.
- At `packets >= 10` and `events == 0`, GUI explicitly instructs the user to keep the listener running and press game Refresh or re-enter the level.
- Existing saved state remains visible but is not treated as a new network update.

Validation: full suite `121/121` passed after continuous listener changes; final focused framing/controller/GUI suites also passed. Real diagnostics were passive, exact-flow and no-PCAP; no full Tetromino state was fabricated or persisted.
