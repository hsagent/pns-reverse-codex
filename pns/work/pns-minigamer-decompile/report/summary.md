# PNS MiniGamer case report

Полный русскоязычный отчёт: [`../../../2026-11-07_reverse-PNS-MiniGamer-report.md`](../../../2026-11-07_reverse-PNS-MiniGamer-report.md).

Scope: [`../scope.md`](../scope.md). Анализ выполнен статически; EXE, bytecode, runtime и восстановленный код не запускались.

## Findings

### F-001
- severity: n/a_re
- evidence_ids: [E-001, E-002]
- confidence: high
- location: PNS_MiniGamer.exe / CArchive overlay
- status: validated
- category: reverse_algo
- impact: приложение является PyInstaller/CPython 3.11 bundle; нативный loader не содержит основную прикладную логику

### F-002
- severity: n/a_re
- evidence_ids: [E-003, E-004, E-005]
- confidence: high
- location: main_launcher.pyc and PYZ.pyz_extracted/modules
- status: validated
- category: reverse_algo
- impact: PyArmor 015570 statically unpacked; получены 109 disassembly/source sets, но 84 BCC fragments требуют отдельного native analysis

### F-003
- severity: n/a_re
- evidence_ids: [E-004, E-005]
- confidence: high
- location: artifacts/pyarmor-unpacked/**/*.1shot.cdc.py
- status: validated
- category: other
- impact: cdc source экспериментален и может быть неполным; paired das является основным представлением

### F-004
- severity: n/a_re
- evidence_ids: [E-006]
- confidence: high
- location: ../../reconstructed
- status: validated
- category: other
- impact: создана отдельная owner/offline source-сборка без remote auth; Blockudoku и Solitaire готовы, семь игр остаются явно незавершёнными

## Path

### P-001
- path_type: solve
- start: PNS_MiniGamer.exe
- goal: static representation of application code
- steps:
  1. Sample identity and fixity — E-001 — F-001
  2. PE/PyInstaller/CPython identification and extraction — E-002 — F-001
  3. Static PyArmor runtime extraction — E-003 — F-002
  4. Entry point and module recovery to das/cdc/BCC artifacts — E-004, E-005 — F-002, F-003
- residual_risks: Python 3.11 decompiler incompleteness and native BCC function bodies

### P-002
- path_type: solve
- start: recovered DAS/CDC contracts and rightsholder authorization
- goal: runnable owner/offline source milestone
- steps:
  1. Replace remote authentication with local OwnerAccessPolicy — E-006 — F-004
  2. Reconstruct and test Blockudoku and Solitaire core algorithms — E-006 — F-004
  3. Install hash-verified Qt Essentials in a project venv — E-006 — F-004
  4. Validate 21 tests, two JSON CLI paths and tracked GUI startup — E-006 — F-004
- residual_risks: seven games remain pending because their critical logic is incomplete or BCC-native
