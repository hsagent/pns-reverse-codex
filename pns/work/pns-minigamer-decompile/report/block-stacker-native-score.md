# Block Stacker native recovery checkpoint — 2026-11-21

## Result

Two offline BCC modules are now statically readable in IDA/Hex-Rays using
Windows x64 ABI. No original executable or extracted code was executed.
`notes/native-analysis/recover_bcc.py` prepares static-only analysis containers,
exports pseudocode and records source hashes/registered function addresses.
The containers are analysis artifacts: do not load or execute them as DLLs.

The extractor ELF has four sections, no null section and shstrndx=259.
A repaired ELF opens, but selects an unsuitable ABI. The final PE wrapper
preserves the complete original payload at raw offset512 / RVA0x1000.
Thus a native address maps back to original file offset `address-0x180001000`.
Registration-table order is matched to ordered Python BCC stubs; the counts
agree (7 score methods and21 merge methods). This is an analytical association,
not execution-based verification. There are two additional score-container
null stubs, which are not Python BCC methods.

## Score reference implementation

`reconstructed/pns_minigamer/core/block_stacker_score.py` implements the
recovered score interpretation behind an explicit immutable configuration.
It has no environment/default configuration discovery and no simulator/UI
integration. Strict input validation intentionally differs from recovered
integer coercion. Its tests are specifications, not a native execution oracle.

- Base: sum of counts removed in the wave times configured per-card score.
- Combo counter: number of burns across waves within one placement.
- Combo index: counter minus configured starting threshold, clamped to the
  highest configured bonus ID and zero.
- New bonus: cumulative configured bonus at the new index minus the amount
  already awarded for the placement. It is not paid repeatedly in later waves.
- A fresh placement uses fresh state. An empty wave preserves prior state.

Native score entry: offset0x12f0, analysis address0x1800022f0.
`get_real_combo_score` cumulative summation is also visible in Python bytecode.
E-056 supports one single-burn result (+11) only; live combo settings, caps,
simultaneous burns and cascades are not independently game-validated.

```mermaid
flowchart LR
    A[Extracted BCC bytes] --> B[Static Windows ABI wrapper]
    B --> C[IDA pseudocode and registration map]
    C --> D[Explicit-config reference scorer]
    D --> E[Offline specification tests]
    F[Live game settings and burn schedule unverified] --> G[Solver integration remains disabled]
```

## Remaining work

The multi-neighbour selector is now located at original offset0x8130,
analysis address0x180009130. Its semantics, donor recheck scheduling and
score-dependent unlock ordering still need reconstruction before bounded
plan search can be enabled. No further operator move is needed for this
static-analysis step.

## Reproduction and side effects

Set process IDADIR to the installation listed in tool-index, then execute:

```powershell
.\pns\.venv\Scripts\python.exe -B pns/work/pns-minigamer-decompile/notes/native-analysis/recover_bcc.py --reuse
```

IDA creates local analysis databases and pseudocode next to the wrappers.
First import without IDADIR also created the default empty-path IDA config
at `%APPDATA%\Hex-Rays\IDA Pro\ida-config.json`; subsequent calls use the
process-only IDADIR override. No AI client settings, hooks or MCP settings
were changed. The unavailable MCP service was not started.

Validation: 342 application tests passed in6.699s. Routing:178/178;
routing coherence:all passed; smoke:12 script parses and9/9 routes, zero
failures. All three repository test commands returned exit0. Payload bytes,
source hashes and unique registration addresses were checked for both modules.
