# Tetromino Master fragmented piece refill aggregation

Дата: 2026-11-15. Matching Master remains unchanged.

## Defect

The server emitted a refill as several pieces-only events containing different slots. The first partial event consumed confirmed-board carry; a later event then replaced the visible set with its single last piece. The board remained protected, but only one new shape was displayed.

## Fix

- Consecutive pieces-only events are accumulated by slot for 350 ms.
- Slots `1`, `2`, `3` flush immediately when all are present.
- A repeated slot starts a new batch instead of mixing generations.
- One merged event updates the visible pieces and consumes confirmed-board carry once.
- A quiet partial batch still applies after the debounce as the current remaining-piece set.
- Reconnect, full-state event and window close clear pending fragments.
- Confirmed board remains visible; solver stays gated unless carry/manual confirmation is valid.

Validation: `126/126` full tests passed. Regression tests cover three separate slot messages merging into one set over an unchanged confirmed board, plus a one-slot partial update after explicit flush.
