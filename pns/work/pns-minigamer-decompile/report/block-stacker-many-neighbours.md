# Multi-neighbour selector checkpoint — 2026-11-21

## Recovered selector and implementation

Native source offset0x8130, Windows analysis address0x180009130,
`CardMasterMergeLogic._select_for_many_neighbors` / `__pyarmor_bcc_35356__`.
Native pseudocode is retained in `notes/native-analysis/card_master_merge_logic-win64.c`.
Caller `_select_merge_cells` routes two neighbours with expected_count2 and
three or more with expected_count3. Original adjacency input order is retained.

The first native loop filters NOT-pure candidates. The extra truth test uses
inverted boolean singletons (+240 false/+232 true); the same inversion is
also visible in get_card_place_steps' missing-start-cell test.

- No mixed neighbours: first same-colour neighbour donates to current.
- One mixed neighbour: that neighbour donates to current.
- Two mixed neighbours: choose by next-colour connection count; with none,
  choose first. Equal positive connection counts compare total connected top
  counts, with second winning a remaining tie (Python bytecode next selector).
- Three or more mixed neighbours: inspect only first three. Native code
  computes max(n0,n1), then overwrites it with max(n0,n2). Compare to n0,
  then n1, otherwise choose third. This source quirk is deliberately retained.

The simulator uses the selector, but does not enable the live solver. Burn
scheduling, score config and unlock processing keep their unsupported gates.
Tests establish source-derived behavior, not independent parity with the game.

## Validation

20 targeted tests initially passed; after adding end-to-end lower-layer and
eight-layout conservation cases, full suite:347 tests in6.749s, OK.
Previously unsupported all-pure fan-in is now tested end-to-end.
Both input immutability and exact no-burn material conservation are checked.
Repository checks also passed: routing178/178, coherence all pass,
smoke9/9 routes and zero failures, all three command exit codes0.

## Next operator probe, not yet performed

Current authoritative snapshot:score78, red5 wait28 and cyan4/yellow2 wait29.
Preparatory source simulation produces zero merges and zero score changes:
1. Place wait28 (red5) at cell9, formerly occupied by orange8.
2. Place wait29 (yellow2 on cyan4) at empty cell15.
Expected new waits:30 (colour6/4 then yellow1),31 (pink1 then red3),32 (orange2).
Then wait31 at cell10 would touch red4 at cell3 and red5 at cell9.
The existing simulator reaches its explicit donor-recheck/burn boundary on
that third placement. Observe exact merge order, pink remainder position,
final red position, score and eventual refreshed full DTO before lifting it.
These are proposed operator actions, not claimed observations. No game
control, live capture or screenshot persistence was performed by the agent.

```mermaid
flowchart LR
    A[More than one matching neighbour] --> B[Mixed-layer candidates]
    B --> C[Recovered donor selection]
    C --> D[Transfer top layer]
    D --> E{Burn and exposed donor layer?}
    E -->|yes| F[Explicit unsupported scheduling boundary]
    E -->|no| G[Continue source-supported simulation]
```
