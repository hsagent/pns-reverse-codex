# Red12 operator video verification — 2026-11-21

Operator recording: Russian Underground VR, 2026-11-21 15:06:00.02,
duration7.2s, 504x950 at60fps. SHA256:
`270c3460e423187c8ca5039b173187552941f0276f1bcd88b5d729ba1d5deb6b`.
Original video remains in the user-specified Videos directory, unchanged.
Windows MediaComposition produced temporary thumbnails at0.25s spacing.
No game binary or extracted native code was executed.
Automatic policy review blocked deletion of those temporary JPEGs. They remain
in notes/native-analysis/video-probe-temp; cleanup is not claimed complete.

## Observed sequence

- 0s: score78; prepared red4 at cell3 and red5 at cell9; waiting card31
  has pink1 below red3. The before DTO used in the fixture is the prepared
  prediction previously confirmed visually, not an original pre-move capture.
- Approximately1.75s: red4 transfers from cell3 to the newly placed card at10.
- Approximately2.5s: combined red7 transfers from10 to red5 at9.
- Approximately3.5s: red12 occupies9; pink1 remains at10.
- Approximately5s: burn animation displays12.
- By6s: score90 and red12 removed; pink1 remains at10.

The refreshed sanitized server DTO independently confirms score90, ten board
stacks, waits30/32, pink1 at10 and empty cells3/9. All other card/layer data
match the source-derived prediction. Active-cell membership is unchanged,
but the server refresh permutes the list order.

## Narrow implementation extension

The simulator permits a donor recheck before burn only when the exposed donor
and pending rechecks have no available matching neighbours or burnable tops.
An active donor cascade still raises UnsupportedSimulationError.

Optional explicit ScoreConfig now enables reference scoring. With score locks,
starting score must be exact and every threshold must remain strictly above
the projected result. Reaching/crossing a threshold remains unsupported, as
does an already inconsistent lock map. No game configuration is inferred.
Score78->90 agrees with per_card_score1/start_combo1 for one burn; this does
not independently validate the combo table or more complex burn scheduling.

Regression fixture: `reconstructed/tests/fixtures/block_stacker_red12_video.json`.
Test checks transfers, burn cell/count, full remaining card data, queue,
refresh groups, active-cell membership, locks and score12 gain. Additional
tests cover exact-threshold rejection and unknown starting score.

Full offline suite:352 tests in7.387s, OK; final repeat after isolated pure-wave
support:352 in6.334s, OK. Solver UI remains disabled.

Repository-wide verification is currently failing independently: routing48/178
pass,130 fail because entry SKILL.md files are missing, including skills/SKILL.md
and skills/reverse-engineering/SKILL.md. Coherence/smoke also fail on missing
files. Those files were not restored over possible parallel workspace edits.

An offline beam search (depth4,width12,864 nodes) found a proposed +15 path
while rejecting22 unsupported branches. This is not an optimality proof and
does not validate game combo settings. Proposed actions/expected states are
in notes/block-stacker-green15-plan.json; none is claimed performed.

```mermaid
flowchart LR
    A[Red4 at3] --> B[Red3 over pink1 at10]
    B -->|red7| C[Red5 at9]
    C --> D[Red12 burns at9]
    D --> E[Score78 to90]
    B --> F[Pink1 stays at10]
```
