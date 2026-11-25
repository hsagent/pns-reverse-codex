# Tetromino Master outbound placement tracking

Дата: 2026-11-15. Matching Master remains frozen.

## Discovery

An explicitly approved exact-tuple bidirectional schema diagnostic captured a client-to-server JSON object with keys:

```text
battleId, row, col
```

No confirmed piece/slot identifier was present. `battleId` is never retained. The sanitised placement event contains only bounded `row`, `column` and `coordinate_base=unconfirmed`.

## Production behavior

- Tetromino listener now uses a bidirectional BPF restricted to one exact selected connection.
- Server-to-client messages continue to supply full-state or pieces-only events.
- Client-to-server messages can supply sanitised placement events.
- The GUI compares observed coordinates with the current recommended move using four bounded interpretations: 0-based/1-based and row-column/column-row.
- If the observed coordinate matches the current recommendation, the assistant advances one confirmed step and applies placement plus all simultaneous clears to the local field.
- If there is no active recommendation or coordinates do not match, the assistant does not guess the piece. Tracking is invalidated and manual field synchronization is required.
- Automatic clicks, packet transmission, battleId persistence and process injection remain absent.

## Manual fallback

For a level already changed before listener synchronization, the user can click `Обновить поле вручную`, mark occupied cells and confirm. Subsequent matching placement events maintain the board automatically; a later pieces-only refill replaces shapes over the confirmed field.

Validation: `125/125` full tests passed, including outbound parser, bidirectional BPF, immediate controller event, coordinate matching, local clear replay, stale/mismatch rejection and GUI flow.
