# Tetromino Master confirmed board persistence

Дата: 2026-11-15. Matching Master remains unchanged.

## Persistence

Explicitly confirmed occupancy is atomically stored as:

```text
reconstructed/captures/tetromino_confirmed_board.json
```

The file contains only axis order and occupied 9x9 coordinates. It contains no pieces, payload, endpoints, battleId, process data or auth/session values.

The board is saved after:

- manual field confirmation;
- each user-confirmed solver step;
- each observed outbound placement matching the current recommendation;
- authoritative full-state event.

It is loaded before the latest pieces-only snapshot after restart. A mismatching observed move invalidates and deletes the saved field instead of preserving incorrect state.

## Outbound placement

Exact bidirectional capture found client JSON keys `battleId,row,col`. Production discards battleId and retains only bounded row/col. Coordinate matching checks 0/1-based and row/column-swapped interpretations against the active recommended move. Only a matching move is applied automatically; otherwise manual resynchronization is required.

## Validation

`125/125` full tests passed. Regression coverage confirms persistence uses a temporary test path, an observed placement advances the confirmed field, a pieces-only event replaces shapes over that field, and no test writes into the real project capture directory.
