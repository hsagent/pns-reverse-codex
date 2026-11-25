# Bounded source-model planner — 2026-11-21

Implemented `core/block_stacker_planner.py` as an offline API over supported
simulator transitions. Callers must supply ScoreConfig and exact starting
score. No live configuration is guessed, no game action/capture occurs and
the diagnostic window/solver-readiness flag remain unchanged.

Limits bound depth, beam width, attempted transitions (including failures)
and monotonic elapsed time. Results retain pruning counts, unsupported reasons
and a reproducible blocked prefix per reason. Empty future queues are treated
as a data horizon, not victory. Beam search makes no global-optimality claim.

Score105 input was independently confirmed after operator reentry (E-063).
An explicit reference profile search reached a supported score117 via
35->12,33->3,37->2. It examined2046 transitions, pruned1903 candidates and
rejected23 active-donor branches. These are model predictions, not performed
operator moves or live certification of the combo profile.

One blocked branch gives a focused next observation: preparations35->12 and
33->2, then card37->9 exposes blue2 beside blue4 while yellow12 is burnable.
Record whether blue recheck precedes yellow burn, final blue location/count
and score. The observed result is needed before removing that scheduling
guard. Full proposed baseline/preparations are in
`notes/block-stacker-active-donor-probe.json`.

Validation:360 offline tests in6.187s,OK. Six planner tests exercise recorded
move search, deterministic timeout, node budget, rejected branches, unknown
queue horizon, invalid limits and input-score/config requirements.

Repository checks were also rerun: routing48/178 pass,130 failures because
required SKILL.md entrypoints are missing. Coherence/smoke fail on the same
missing files (all three exit1). This is not reported as a green repository
check; no unrelated skill restoration was performed.

Operator video16:06:19.05 confirms only preparation35->12 so far (E-065),
orange6 at12,empty18,score105. Preparation33->2 has been requested; the
blocked transition37->9 has not yet been observed.

```mermaid
flowchart LR
    A[Confirmed sanitized snapshot] --> B[Bounded candidate moves]
    B --> C{Supported transition?}
    C -->|yes| D[Rank score and free space]
    C -->|no| E[Record blocked example]
    D --> F[Keep bounded beam]
    E --> G[Focused operator observation]
    F --> B
```
