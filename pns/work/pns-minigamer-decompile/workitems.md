# Work Items

| ID | title | role | targets | surface | status | evidence | notes |
|----|-------|------|---------|---------|--------|----------|-------|
| WI-001 | Establish scope and auth | lead | case | process | completed | | offline owner-operated sample; roles and exclusions recorded |
| WI-002 | Preserve and extract PyInstaller archive | cre | PNS_MiniGamer.exe | binary | completed | E-001, E-002 | verified copy; CArchive/PYZ extracted without execution |
| WI-003 | Decompile application Python bytecode | cre | extracted .pyc | python-bytecode | completed | E-003, E-004, E-005 | PyArmor statically unpacked; .das primary, .cdc.py experimental |
| WI-004 | Validate artifacts and report limitations | lead | case artifacts | report | completed | E-001, E-002, E-003, E-004, E-005 | formal report at project root |
| WI-005 | Build owner/offline source milestone | lead | reconstructed | source | completed | E-006 | owner policy, registry, Blockudoku, Solitaire and PySide6 UI |
| WI-006 | Validate source milestone offline | lead | reconstructed | test | completed | E-006 | 21 unittest/offscreen checks, two JSON CLI paths and visible GUI start |
| WI-007 | Reconstruct validated offline game cores | cre | recovered CDC/DAS contracts | source | completed | E-007 | Match-3 classic, Water Sort and Matching Master added; 38 tests pass |
| WI-008 | Recover remaining native contracts | cre | BCC-dependent algorithms | reverse | pending | | Hexa Sort, Slidris, Tidy Master and Card Duel require native contract recovery |
| WI-009 | Validate Matching Master passive capture | lead | Ethernet 3 / TCP src 8013 | capture | completed | E-008 | 180 sanitised cards; no raw pcap/tokens/endpoints persisted |
| WI-010 | Iteratively recapture revealed Matching Master tiles | lead | sanitised snapshots | capture | pending | | current snapshot has 45 unknown covered tiles; solver_ready=false |
| WI-011 | Provide assistant-only Matching Master progress hints | lead | captured blocker graph | source | completed | E-009 | manual IDs/coordinates only; no game control or packet transmission |
| WI-012 | Maximize known Matching Master progress before recapture | lead | captured blocker graph | source | completed | E-010 | longest found terminal path; 62 manual moves; five unknown tiles revealed |
| WI-013 | Visualize Matching Master board and manual steps | lead | owner GUI | source | completed | E-011 | layered board, unknowns, buffer, current/future/done highlighting |
| WI-014 | Improve board readability and add passive rescan button | lead | owner GUI | source | completed | E-012 | top labels only, current-step highlight, bounded in-GUI Npcap refresh |
| WI-015 | Add explicit no-solution and unknown-bypass states | lead | Matching Master planner/UI | source | completed | E-013 | full solution / recapture / incomplete search / no solution outcomes |
| WI-016 | Accelerate Matching Master search and diversify strategies | lead | owner solver venv | source | completed | E-014 | bitmask + Numba JIT; 20M states/18s; 75 moves on retained snapshot |
| WI-017 | Add transposition pruning and match reference search depth | lead | Numba JIT solver | source | completed | E-015 | 84 moves on same 195/141/54 snapshot; 10M states/19.9s |
| WI-018 | Add screenshot crop editor and tile icon atlas | lead | Matching Master visual assistant | source | completed | E-016 | manual crop, 01–16 PNG, instant board refresh |
| WI-019 | Preserve tile image under current-step highlight | lead | Matching Master visual assistant | source | completed | E-017 | transparent green outline, no image-covering fill |
| WI-020 | Build Blockudoku parser/catalog/visual assistant | lead | Укладчик блоков | source | completed | E-018 | dynamic 9x9, shapes 1–63/111, axis selector, passive capture controller |
| WI-021 | Validate live Blockudoku wire state and axes | lead | Tetromino game flow | capture | completed | E-030 | DTO wire format corrected; events-7 accepted as working by operator on 2026-11-16 |
| WI-022 | Correct module mapping to Tetromino Master | lead | registry/UI/reports | source | completed | E-019 | internal blockudoku module maps to Tetromino Master, not Block Stacker |
| WI-023 | Add bounded continuous PC/LDPlayer Tetromino listener | lead | exact game-owned TCP 8013 flows | capture | completed | E-019 | Job-owned tree, reconnect supervisor, incremental parser, 120 offline tests |
| WI-024 | Fix LDPlayer listener diagnostics and stream resync | lead | Ld9BoxHeadless exact flow / Ethernet 3 | capture | completed | E-020 | packet/event counters, binary-prefix resync, 121 tests |
| WI-025 | Support simultaneous PC/LDPlayer discovery and persistent exact-flow listening | lead | PC game.exe / LDPlayer headless | capture | completed | E-021 | explicit source/interface, reconnect supervisor, Job-owned tree, 121 tests |
| WI-026 | Diagnose Tetromino listener without redraw | lead | LDPlayer exact flow / UI status | capture | completed | E-022 | host tree works; no state event; explicit packets-vs-events guidance |
| WI-027 | Track Tetromino field across pieces-only events | lead | local confirmed board / GUI | source | completed | E-023 | confirm-step replay, manual cell editor, stale-board guard retained |
| WI-028 | Observe outbound Tetromino placements and update confirmed field | lead | exact bidirectional LDPlayer flow | capture | completed | E-024 | sanitised row/col only, suggested-move match, manual fallback |
| WI-029 | Persist confirmed Tetromino board across restarts | lead | local sanitised board state | source | completed | E-025 | atomic 81-bit occupancy save, mismatch invalidation, 125 tests |
| WI-030 | Preserve visible board across pieces-only refills | lead | Tetromino GUI state branch | source | completed | E-026 | confirmed-board override retained, new pieces visible, solver remains gated |
| WI-031 | Aggregate fragmented Tetromino piece-slot refills | lead | pieces-only event debounce | source | completed | E-027 | historical implementation; snapshot semantics corrected by WI-032/E-028 |
| WI-032 | Replace Tetromino manual step gates with immediate event updates | lead | parser/controller/state/UI | source | completed | E-028 | full slot snapshots, no content dedup/debounce, model provenance, 155 offline tests |
| WI-033 | Recover actual capture adapter, reset and uninterrupted solver | lead | Tetromino events-5 | source/capture | completed | E-029 | dynamic Win32 adapter matching; preserved solver on identical inputs; 204 tests |
| WI-034 | Validate actual Tetromino board and pieces message | lead | one approved LDPlayer game flow | capture | completed | E-030 | actual DTO schema found; working field/piece result confirmed by operator on 2026-11-16 |
| WI-035 | Decode observed blockMap object values and retain valid components | lead | Tetromino events-7 | source/protocol | completed | E-030 | actual map has 18 DTO-valued cells; corrected decoder, first-frame redraw, 214 offline tests |
| WI-036 | Verify events-7 real level-entry redraw | lead | active Tetromino game flow | capture | completed | E-030 | operator confirmed "works" on 2026-11-16; stable checkpoint accepted without another agent-run capture |
| WI-037 | Recover Tetromino events-7 runtime pipeline | lead | capture adapter / field and piece normalizer / solver lifecycle | source/protocol | completed | E-031 | dynamic adapter, independent components, stable solver input key, 214 tests |
| WI-038 | Verify events-7 post-recovery live redraw | lead | active Tetromino game flow | capture | completed | E-032 | live full_state: 27 occupied cells, slots 1/2/3, shapes 23/18/14, zero decoder errors |
| WI-039 | Fix Matching Master capture button lifecycle | lead | dynamic adapter / exact LDPlayer flow | source/capture | completed | E-033 | removed stale GUID, Job-owned 15s host, visible exit status, 218 tests |
| WI-040 | Validate new Matching cards snapshot after lifecycle fix | lead | active Matching Master level | capture | completed | E-034 | operator confirmed Matching Master capture function works on 2026-11-17 |
| WI-041 | Fix fragmented Tetromino refill after three placed figures | lead | Tetromino events-8 controller/state | source/protocol | completed | E-035 | explicit batch IDs, direct 3→3 refill, reconnect isolation, 230 tests |
| WI-042 | Verify events-8 fragmented refill on next live three-piece cycle | lead | active Tetromino flow | capture | pending | | bounded post-fix trace received 10 packets but no Tetromino event during its window |
| WI-043 | Harden events-8 generation boundaries and reconnect isolation | lead | controller batch IDs / state reducer | source/protocol | completed | E-036 | 750ms explicit batches, direct refill, network-board preservation, reconnect reset, 230 tests |
| WI-044 | Runtime-verify events-8 next three-piece refill | lead | active Tetromino game cycle | capture | pending | | post-fix trace contained packets but no Tetromino event |
| WI-045 | Replace score-only refill merge with event-bounded events-9 model | lead | controller/state/GUI | source/protocol | completed | E-037 | immediate slots, batch boundaries, direct refill, reconnect isolation, 230 tests |
| WI-046 | Runtime-verify events-9 refill after all three pieces | lead | active Tetromino game cycle | capture | pending | | requires next real refill after restarting events-9 GUI |
| WI-047 | Make Tetromino events immediately authoritative without manual step gate | lead | parser/controller/state/GUI | source/protocol | completed | E-038 | all ordered events, full slot snapshots, stable solver inputs, 230 tests |
| WI-048 | Runtime-verify events-9 immediate refill with event trace | lead | active Tetromino game cycle | capture | pending | | restart events-9; inspect sanitised event_trace if runtime differs |
| WI-049 | Disable unsafe Tetromino field prediction by default | lead | Tetromino events-10 state/GUI/cache | source | completed | E-040 | prediction cache rejected, overlay only, pieces do not invent geometry, 229 tests |
| WI-050 | Runtime-verify events-10 first placement | lead | active Tetromino game cycle | capture | pending | | restart events-10 and confirm no extra occupied cells after first move |
| WI-051 | Apply confirmed outbound Tetromino placements before next server blockMap | lead | events-15 exact bidirectional flow | source/protocol | completed | E-046 | blockMapKey/coord schema, slot removal, clears, solver refresh, 231 tests |
| WI-052 | Runtime-verify events-15 first actual placement | lead | active Tetromino game cycle | capture | completed | E-047 | operator accepted events-15 as working checkpoint on 2026-11-19 |
| WI-057 | Reconstruct Block Stacker protocol and core | cre | recovered hexa_sort module | reverse/source | in_progress | E-048 | stage-1 immutable DTO/35-cell geometry/bounded parser ready; live layer order, merges/scoring and solver remain unverified |
| WI-051 | Add passive screen synchronization for exact post-move field | lead | Tetromino events-12 PC/LDPlayer window | source/desktop | completed | E-043 | in-memory capture, calibrated 9x9 classifier, editable confirmation, 242 tests |
| WI-052 | Runtime-calibrate Tetromino board and verify one post-move resync | lead | allowlisted PC/LDPlayer window | desktop | pending | | user must select board rectangle, correct preview and confirm once |
| WI-051 | Add fail-safe Tetromino screen synchronization | lead | events-12 LDPlayer/PC visual assistant | source/desktop | completed | E-042 | in-memory window capture, calibration, editable preview, no screenshot persistence, 242 tests |
| WI-052 | Runtime-calibrate Tetromino board rectangle and verify one post-move resync | lead | allowlisted game window | desktop | pending | | user must select board rectangle, correct preview and confirm once |
| WI-053 | Remove screen/manual/prediction field sources and enforce traffic-only Tetromino | lead | events-13 GUI/state lifecycle | source/protocol | completed | E-044 | startup empty; server blockMap and blockBaseDtoMap only; 221 tests |
| WI-054 | Runtime-verify events-13 enter/place/full-state/autosolve cycle | lead | active Tetromino flow | capture | pending | | restart events-13 and observe one full state after a placement |
| WI-055 | Remove all screen/manual Tetromino paths from source | lead | events-13 source tree and GUI | source | completed | E-045 | screen modules/tests deleted; startup empty; traffic-only UI; 224 tests |
| WI-056 | Runtime-verify final events-13 enter/place/full-state/autosolve cycle | lead | active Tetromino flow | capture | pending | | old GUI still running; must restart final source build |
| WI-051 | Runtime-verify Tetromino snapshot replacement semantics | lead | events-11 active LDPlayer flow | capture | completed | E-041 | 17 events, 9 full states, network field current, refill cycles observed live |
| WI-049 | Disable unsafe Tetromino field prediction by default | lead | Tetromino events-10 state/GUI/cache | source | completed | E-039 | prediction cache rejected, overlay only, pieces do not invent geometry, 232 tests |
| WI-050 | Runtime-verify events-10 first placement | lead | active Tetromino game cycle | capture | pending | | restart events-10 and confirm no extra occupied cells after first move |
| WI-058 | Integrate Block Stacker diagnostic traffic monitor | lead | registry / MainWindow / separate Block Stacker window and controller | source | completed | E-048, E-049 | 319/319 offline tests; operator confirmed current application launch; monitor remains implemented=false; accepted Tetromino and Matching sources untouched |
| WI-059 | Validate real Block Stacker DTO and layer interpretation | lead/cre | one approved Puzzles & Survival PC or LDPlayer flow | capture/protocol | completed | E-050, E-051, E-052, E-053 | layers confirmed bottom-to-top/last is top; lock thresholds and visuals mapped; unchanged repeated server DTO proves local progression must be simulated; E-051 one-move attribution withdrawn |
| WI-060 | Reconstruct deterministic Block Stacker placement simulator | cre | recovered card_master_merge_logic/hexa_solver + live constraints | reverse/source | completed | E-053, E-054, E-055 | supported subset passes 15 targeted and 334 full tests after four review fixes; ambiguous BCC/score/cascade paths fail closed; solver UI remains disabled |
| WI-061 | Recover Block Stacker BCC selection, score/combo and bounded plan search | cre | native BCC/static config + controlled live burns | reverse/runtime | in_progress | E-056,E-057,E-058,E-060,E-062,E-063,E-064,E-070,E-072,E-073,E-074,E-075,E-081,E-084,E-085,E-086,E-087,E-088 | native FIFO/burn waves;controlled red12+pink11 double burn confirms score35->64 and live combo bonus6,correcting provisional bonus5;unlock interleaving at300/450 remains;UI solver disabled;390 tests passed before evidence-only update |
| WI-062 | Restore Block Stacker framing after binary-header punctuation | lead/cre | exact PC game8013 flow / source monitor | source/protocol | completed | E-082,E-083,E-084 | traffic-4 operator-confirmed;independent24 and35 DTOs;390 app tests;old140 round kept separate |
| WI-063 | Distinguish active idle Block Stacker capture from stopped host | lead | monitor heartbeat / own host / exact tuple | source/ui | completed | E-088,E-089 | no timeout reproduced;host/TShark and tuple remained active;heartbeat shows active state and packet age;live combo35->64 regression;392/392 tests |
| WI-064 | Continue cross-client Block Stacker history with semantic checkpoint verification | lead | archived Kilo DTOs / immutable snapshot comparison / offline plan replay | source/offline | completed | E-090,E-091 | Kilo purple5 mismatch disproved;full152 endpoint retained;new pure comparison API;399 tests pass;152->208 is unperformed candidate;only first54->8 requested |
| WI-065 | Validate resumed152 plan against independent live checkpoints | lead | operator moves / full sanitized DTO / known preview | runtime/offline | completed | E-092,E-093,E-094,E-095,E-096,E-097,E-098 | All7 actions fully confirmed152->208/12cards;purple/yellow andblue donor ordering onvideo;401 app tests;highercombo/unlock still open;subsequent ADB continuation is WI-066 |
| WI-066 | Execute and independently verify the post208 plan through authorized LDPlayer ADB | lead | existing instance1 / guarded game UI / exact-flow passive capture | runtime/source | completed | E-099,E-100 | All11 modelchecked placements confirmed through243/16cards;7futuregroups;queue recenter handled;source/target/menu guards;402 tests;not a general bot or GUI solver integration |
| WI-067 | Resume restarted LDPlayer, verify243->299 and support one inert unlock | lead | ADB/one selected socket/static E074-E075 | runtime/source | completed | E-101,E-102,E-103 | Fifteen more placements fully confirmed through310;lock300 removed with no new action;case capture selects owning adapter;415app tests;active unlock scheduling and450 remain open |

## Coverage

- [ ] Recon/analysis complete for in_scope assets
- [ ] Critical/High candidates triaged (or N/A for pure RE)
- [ ] Validated findings have Evidence (E-*)
- [ ] Path documented (attack/call/solve)
- [ ] Timeline continuous across major phases
- [ ] Report via docs-generator
- [ ] field-journal anonymized

## Refs
- skills/ops/timeline-workitem.md
- skills/ops/evidence-finding-path.md
