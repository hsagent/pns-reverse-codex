# Matching Master transposition search

Дата: 2026-11-13. Эта запись supersedes E-014 benchmark result.

## Improvement

Recovered solver design showed a 128-bit state fingerprint and transposition table. The owner solver now implements:

- two independently mixed 64-bit state hashes;
- alive/removed tile state plus sorted buffer content in the key;
- fixed in-memory transposition table for duplicate-state pruning;
- ten deterministic move-order variants;
- Numba JIT DFS with explicit buffer/triple rules;
- 10M-state budget calibrated to about 20 seconds;
- QThread GUI execution so the visual assistant remains responsive.

## Same-state benchmark

Snapshot: `195 total / 141 known / 54 unknown`.

| Version | Best terminal path | States | Elapsed |
|---|---:|---:|---:|
| Initial Python | 48 | ~47k | 5 s |
| Bitmask/JIT before TT | 75 | 20M | ~18 s |
| Numba JIT + TT | 84 | 10M | 19.9 s |

Reference tool screenshot reports `81` on the same `195/141/54` state. The owner solver now exceeds that depth without game control or packet transmission.

Final buffer length is 6 and six unknown tiles are exposed for the next sanitised recapture. The route remains heuristic (`numba_heuristic_limit`), not a proof of global optimum.

Validation: `66/66` tests passed; project `pip check` passed.
