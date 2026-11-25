# Tetromino Master pieces-only board preservation

Дата: 2026-11-15. Matching Master remains unchanged.

## Defect

The confirmed occupancy file existed and contained the correct board, but the pieces-only GUI branch executed:

```text
current_board_override = None
```

immediately before drawing new pieces. Since the network event contained `board=null`, the visual board became empty even though a persisted confirmed board was available.

## Fix

- Pieces-only branch retains `confirmed_board` as `current_board_override`.
- Rendering prefers explicit confirmed occupancy over network `board=null`.
- New current pieces are displayed immediately over last-confirmed field.
- Solver remains disabled unless carry was explicitly authorized by completed steps/manual confirmation.
- Outbound row/col matching continues to update and persist the board.
- Mismatching observed move still invalidates/deletes confirmed state.

Validation: `126/126` full tests passed. A regression test verifies pieces-only changes shapes while preserving visible confirmed occupancy and keeping the solve button disabled.
