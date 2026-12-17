# PNS MiniGamer — continuation instructions

## Current checkpoint — 2026-12-12

The operator confirms that all eight implemented solvers work. Card Duel
(`card_duel`) remains unavailable for live verification and is not implemented.
Read `START_HERE_RU.md` and the latest section of
`work/pns-minigamer-decompile/notes/TRANSFER_STATE.md` first. The November
rounds and `solver_readyFalse` statements below are historical checkpoints;
they do not describe a current game session. Never replay their moves.

The full offline suite passed 819/819 tests on 2026-12-12 before this checkpoint.
Latest Chief Collector heuristic changes require an Owner restart to load.


<!-- active-apk-20261127 -->
Current2026-11-29:local-round3-level12-20261128 is active;always read the live pointer and audit before acting. Latest full DTO:454/600 after independently confirmed123->24;waits121/122 and17known continuation cards remain. The combined beam1024 full-buffer candidate on the saved post123 screenshot reaches568 with10free cells, first action121->16. Six additional per-cell beam1024 searches for historical starts3/4/11/16/30/32 ended at547/557/561/568/553/568;cell32 ties568 with10free. Evidence E-117: every branch was beam-pruned, so no impossibility claim;no route reaches600. Plans remain offline and unsent. Saved-screen pixels are historical;recapture and validate device, board, queue and target before any live input. E-116 records the first_cells filter across search, route retention and pre-input replay;it applies only to the first move and is dropped on rebase. Strict neutral-centre pixels remain required. Phase4 fixture covers77 placements;553 tests pass. Older level11 win and stale243/310 summaries remain historical. No reset, booster, purchase, account/network change;solver_readyFalse remains.

## Язык общения

- Всегда отвечай пользователю по-русски — независимо от языка запроса, кода и документации.
- Код, идентификаторы, команды, пути и сообщения коммитов оставляй на русском, если пользователь не попросил иначе.
- Если пользователь явно просит отвечать на другом языке — выполняй его просьбу.


Read `START_HERE_RU.md` and `work/pns-minigamer-decompile/notes/TRANSFER_STATE.md`
before continuing. The parent repository's RULES.md remains applicable.

- Work on `reconstructed`; run its tests from that directory.
- The level goal supplied by the user is **600 points**.
- Historical E-108: the new round was independently confirmed at31points after20->30,
  eighteen placements since the fresh baseline. The current continuation
  covers15known cards through model108, with14free cells at its endpoint;
  that endpoint is a prediction, not an already achieved score or a win.
  Read the live pointer's continuation_analysis and preserve a better old
  suffix only after --previous-plan / --completed-action full replay.
- New attempt started by the user on2026-11-26: independent full baseline
  `notes/native-analysis/round2-20261126-baseline-server.json` confirms0points,
  two locked stacks and18known cards (3waits plus5future triples). The old432
  round was ended once with explicit authorization; do not restart it again.
  Use the current live pointer and --full-buffer plans; replay the entire
  supplied queue before a placement, then independently verify its endpoint.
- Historical round ended at432 after118->25. E-107 exhausts all100 states
  reachable in the explicit supported model: best score442, then no space.
  This is not proof that the real game is impossible. Automatic placements
  are paused; read the checkpoint's continuation_analysis before any input.
  Never execute the old117/119/120/121 score prefix as a winning plan.
  Case ADB input rejects a successor whose known model graph is proven
  exhausted. Do not bypass this guard or spend boosters. On2026-11-26 the
  user explicitly authorized one ordinary restart with new blocks; see scope.
  Preserve the432 round and capture a separate new-round DTO before input.
- On 2026-11-26 the pending `88 -> 18` placement was independently confirmed:
  `notes/native-analysis/adb88-to18-20261126-transport-fixed-server.json`
  under the case directory: 310 points, 15 stacks, one yellow wait card87.
  Never repeat that placement or use the earlier 16-stack310 board.
- Read the latest TRANSFER_STATE update and per-action full-server audits
  before input. Preserve failed audits; expected output is not server evidence.
- `work/pns-minigamer-decompile/notes/block-stacker-live-checkpoint.json`
  points to the latest independently confirmed action. Check its SHA and audit,
  then inspect newer audits for any sent-but-unverified input before proceeding.
- The already-sent107->19 initially disagreed with the native-only model.
  E-106 and its separate policy-review reconcile the full observed endpoint.
  Never resend107. Native case continuation explicitly uses --recheck-exposed-donors;
  the installed-APK profile implements those rechecks itself and must not mix native switches. Native simulation defaults remain unchanged. Discard stale pre107 plans.
- Game control on another machine requires checking its ADB serial, package,
  resolution, actual field, queue and target ownership. The previous machine's
  absolute paths, process IDs, sockets and coordinates are historical facts.
- Use only ordinary authorized game UI actions and exact-flow passive capture.
  Do not run or instrument the original EXE, send custom protocol requests,
  purchase boosters or change account/network settings. A restart requires
  explicit user authorization; the one ordinary new attempt authorized on
  2026-11-26 must not become an automatic reset loop.
- Keep `solver_ready=False` until the remaining scheduler/config gaps are closed.
- Local configuration belongs in ignored `machine.local.json`; never commit
  credentials, client configuration, raw packet captures or session databases.

Changes already present in the source working tree are intentional. Do not
reset, clean or overwrite unrelated work. A portable export is a working-tree
snapshot, not a claim that all historical files were committed upstream.
