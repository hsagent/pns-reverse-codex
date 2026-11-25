# Tetromino Master local field tracking

Дата: 2026-11-14. Matching Master remains unchanged.

## Problem

The live flow emitted a valid pieces-only event but no current `blockMap`. The GUI correctly refused to replace the board with last-known data, so new pieces were visible only in network state while the old field remained displayed.

## Explicit tracking model

- `Шаг выполнен` confirms that the user manually placed the currently highlighted piece.
- The assistant applies exactly that solver move to its local 9x9 board, including row, column and 3x3 clearing.
- Previous/Next recompute the confirmed board from the original snapshot and confirmed move prefix.
- After every proposed piece is confirmed, `allow_pieces_carry=true`.
- The next pieces-only event may then combine new shapes with that explicitly confirmed board exactly once.
- A new full-state event replaces local tracking with its authoritative `blockMap`.
- Pieces-only event arriving before confirmation still invalidates the hint and cannot use stale field data.

## Manual resynchronization

For an already changed board, the user can enable manual field editing, click occupied cells and press `Подтвердить текущее поле`. That board can then be explicitly combined with current network pieces. No image/OCR guess or packet transmission is used.

Validation: `121/121` full tests passed. Regression test confirms a solved move updates the local board, and a following pieces-only event retains that confirmed board while replacing shapes.
