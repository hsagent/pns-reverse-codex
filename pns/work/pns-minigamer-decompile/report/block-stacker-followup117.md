# Follow-up verification at score117 — 2026-11-21

E-067 records operator video16:22:23.06: actual yellow37->2 transfers yellow3
to yellow9 at1, removes the whole yellow12 layer, leaves blue2 at2 and reaches
score117. The earlier actual green33->9 is retained, not silently replaced
with the originally proposed cell2.

E-068 records screenshot16:29:19.31: cyan36 at16 has total6, the previous
cyan cell15 is empty, score117, queue38 only. This confirms the predicted
endpoint, not independent visual evidence of animation order.

E-069 records screenshot16:33:16.25: purple2-over-orange2 card38 at18,
no score change and queue39/40/41. The next proposed action40->19 should
transfer purple2 downward and then orange6 from12 to18. It remains unobserved.

`tests/fixtures/block_stacker_followup117.json` holds independently described
yellow/cyan endpoints. Full suite362 tests in6.356s,OK. All post105 states
here are reconstructed from visual observations; no refreshed117 server DTO
is claimed. Known repository-level missing-SKILL failures remain separate.

No game control, capture start or original recording modification occurred.

Update: E-070 subsequently confirmed purple5/orange8 on video. E-072 then
confirmed the complete refreshed117 DTO and actual red41at30,not25. See
[scheduler report](2026-11-21_reverse-block-stacker-scheduler-report.md) for
the current source-derived scheduler and remaining boundaries. Earlier
unobserved/pending labels above describe their historical checkpoint only.
