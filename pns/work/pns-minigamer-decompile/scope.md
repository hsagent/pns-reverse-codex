# Case Scope

## meta
- case_id: pns-minigamer-decompile
- created: 2026-11-07T01:21:58.7094133+03:00
- operator: local
- project_root: I:\reverse-skill-main\pns
- primary_skill: reverse-engineering/SKILL.md
- primary_id: R0
- lead_role: lead
- specialist_roles: [cre]
- hint: PyInstaller Python 3.11 offline decompile PNS_MiniGamer.exe
- preset: offline-sample

## auth
- status: granted
- basis: rightsholder
- evidence_of_auth: user confirmation 2026-11-12 (software rightsholder)
- MUST NOT proceed if status != granted

## in_scope
- assets:
  - C:\Users\hs\AppData\Local\Programs\PNS BOT v2\PNS_MiniGamer.exe
  - I:\reverse-skill-main\pns\reconstructed
  - LDPlayer-1 / emulator-5556 / com.global.ztmslg.huawei / existing Block Stacker session
- surfaces: [binary, pyinstaller, python-bytecode, source-project, owner-offline-mode]
- activities: [static_extract, decompile, source_reconstruction, offline_tests, passive_packet_capture, report, adb_game_screen_read, adb_block_stacker_ui_input]

## out_of_scope
- assets: []
- activities: [sample_execution, dynamic_binary_instrumentation, database_access, active_network_requests, tls_decryption, unrestricted_capture, dos, phishing_real_users, unrestricted_exfil]

## network_profile
- mode: authorized_target_only
- notes: |
    Passive local capture of one user-approved PC or LDPlayer game TCP flow on port 8013,
    on the single local adapter owning that selected socket's IPv4 address.
    No active requests, TLS decryption, unrestricted interfaces or raw PCAP retention.
    Bounded protocol diagnostics retain only sanitised game fields and structural counters.
    User-requested game UI input on2026-11-25 may cause the game's ordinary requests;
    no direct protocol requests,replay or custom API calls are authorized by that exception.

## adb_game_ui_authorization_20261125
- basis: user requested agent-executed moves through ADB/LDPlayer,then explicitly signaled emulator and game readiness
- target: LDPlayer instance1,currently emulator-5556,package com.global.ztmslg.huawei
- actions: screenshot reads,mini-game entry/exit for full-state refresh,and model-checked card placements
- command_family: adb -s emulator-5556 exec-out screencap -p;adb -s emulator-5556 shell input tap X Y;adb -s emulator-5556 shell input swipe X1 Y1 X2 Y2 MS
- limits: verify foreground package,device size,score/field/queue before input;verify each result;stop automatic input on mismatch
- excluded_ui: purchases,boosters,account changes,chat,other games or apps,Android settings,package installation
- local_outputs: sanitized game snapshots,game screenshots and bounded structural counters in case notes
- first_placement_disclosed: swipe108,542->253,365 in600ms;card60->cell26;expected score208,green3at32,yellow7at26
- original_sample_boundary: PNS_MiniGamer.exe sample execution and instrumentation remain prohibited

## deliverables
- report: true
- field_journal: true
- diagrams: true
- timeline: true

## constraints
- timebox: {}
- stealth: low
- data_handling: anonymize

## signoff
- ready_for_act: true
- checklist:
  - [x] auth.status = granted
  - [x] in_scope.assets non-empty OR offline sample path set
  - [x] network_profile.mode chosen
  - [x] out_of_scope reviewed
  - [x] roles assigned (see skills/ops/role-map.md)

## ops_refs
- skills/ops/scope-contract.md
- skills/ops/evidence-finding-path.md
- skills/ops/role-map.md
- skills/ops/timeline-workitem.md
- skills/ops/IDENTITY.md
