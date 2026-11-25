# Matching Master JIT search acceleration

Дата: 2026-11-13. Assistant-only и passive-capture ограничения сохранены.

## Dependencies

Проектная venv содержит только hash-verified wheels:

| Package | Version | SHA-256 |
|---|---|---|
| NumPy | 2.5.4 | `A7B1B6353E36A7E50DE2973A38D705C88EE93ADCF120673CEE7F45A4A3FA223A` |
| llvmlite | 0.50.0 | `C20595CC3A76E3C85140FDAFBF9246C732DDF8E0E646BA2F4E4881F87567300D` |
| Numba | 0.68.1 | `6D115039768CC2EB3CC99B32355CA507E1BBC653ECA5492C83AB6399F218DF27` |

Global Python/Path/services were not changed. `pip check` reports no broken requirements. JIT compiles only the new owner solver; recovered bytecode/BCC is not imported or executed.

## Search changes

- compact integer bitmask state instead of frozenset blocker scans;
- ten deterministic strategy variants: triple completion, known unlock, buffer minimization, color continuation, unknown-depth progress and deterministic tie diversification;
- Numba-compiled DFS with explicit buffer capacity/triple removal and branch limit;
- pure-Python bitmask fallback for non-numeric/test inputs;
- `latest cards snapshot` selection across the complete 15-second capture window.

## Benchmark

Retained snapshot: `195 total / 141 known / 54 unknown`.

| Engine | Budget | States | Best terminal path |
|---|---:|---:|---:|
| previous Python | 5 s | ~47k | 48 |
| Python bitmask | 20 s | ~283k | 75 |
| Numba JIT | 18.1 s | 20M | 75 |

Reference screenshot belongs to another state: `165 total / 128 known / 37 unknown`, therefore its `81` moves cannot be compared directly with the retained 195-card snapshot.

## Next validation

Restart owner GUI, press «Сниффер: получить новые данные (15 сек)», and trigger game «Обновить» during that window. Capture now waits for the complete window and selects the last valid `cards` array rather than stopping on the first snapshot. Then rerun the solver on the same current state.

Validation: `66/66` tests passed; `pip check` passed.
