# PNS MiniGamer: отчёт о статической декомпиляции

> Дата: 2026-11-07  
> Режим: offline static analysis  
> Формат отчёта: reverse engineering, `flavor = null`

## 1. Краткий итог

`PNS_MiniGamer.exe` является 64-битным PyInstaller-приложением на CPython 3.11. Прикладные модули дополнительно защищены PyArmor `015570`; значительная часть функций переведена в BCC-native fragments. Архив PyInstaller и PyArmor-слой были обработаны статически: приложение, извлечённый bytecode, runtime и восстановленный код не запускались и не импортировались.

Получены 109 полных дизассемблированных представлений: entry point и 108 прикладных модулей. Для 94 файлов также сформирован Python-подобный `.cdc.py`; этот код экспериментальный и местами синтаксически неполный. Для 84 файлов сохранены BCC-native fragments в `.elf`, поскольку тела соответствующих функций отсутствуют в Python bytecode.

Основные результаты:

- entry point: `work/pns-minigamer-decompile/artifacts/pyarmor-unpacked/main_launcher.pyc.1shot.das`;
- Python-подобные модули: `work/pns-minigamer-decompile/artifacts/pyarmor-unpacked/PYZ.pyz_extracted/modules/**/*.1shot.cdc.py`;
- точное дизассемблирование: `work/pns-minigamer-decompile/artifacts/pyarmor-unpacked/PYZ.pyz_extracted/modules/**/*.1shot.das`;
- BCC-native fragments: `work/pns-minigamer-decompile/artifacts/pyarmor-unpacked/**/*.1shot.bcc.win-x64.elf`;
- исходное извлечение PyInstaller: `work/pns-minigamer-decompile/artifacts/PNS_MiniGamer.exe_extracted`.

## 2. Scope и ограничения

- Scope: [`work/pns-minigamer-decompile/scope.md`](work/pns-minigamer-decompile/scope.md).
- Авторизация: локальный owner-operated sample, offline.
- Включено: статическое извлечение, декомпиляция, дизассемблирование и отчёт.
- Исключено: запуск EXE/bytecode/runtime, динамический анализ, чтение `pns_minigamer.db`, сетевое взаимодействие приложения и анализ updater/Npcap installer.
- Полная временная линия: [`work/pns-minigamer-decompile/timeline.md`](work/pns-minigamer-decompile/timeline.md).

## 3. Идентификация образца

| Поле | Значение |
|---|---|
| Файл | `PNS_MiniGamer.exe` |
| Размер | `180047963` байта |
| SHA-256 | `59C67624B2745C024D3642F7B518517078AF13A1CC240A91B8BFEB590FBD18FA` |
| PE | PE32+, AMD64, Windows GUI |
| CLR | отсутствует |
| Упаковка | PyInstaller CArchive + PYZ |
| Python | CPython 3.11 |
| Защита | PyArmor `015570`, включая BCC mode |
| Entry point | `main_launcher` |

PyInstaller CArchive содержит 1400 записей; PYZ содержит 1911 файлов. Расчётный распакованный размер CArchive составляет `366392396` байт. Имена архивных путей были проверены до extraction: абсолютных путей и `..` не обнаружено.

## 4. Статический PE-анализ

Нативный PE является загрузчиком PyInstaller, а не .NET-сборкой. Таблица импортов сохранена в `work/pns-minigamer-decompile/artifacts/pe-imports.txt`.

Основные импортируемые DLL:

| DLL | Назначение в загрузчике |
|---|---|
| `KERNEL32.dll` | файлы, процессы, память, временный каталог, DLL loading |
| `USER32.dll` | GUI bootstrap и сообщения |
| `COMCTL32.dll` | common controls |
| `ADVAPI32.dll` | access token information |
| `GDI32.dll` | шрифты и GDI objects |

Признаки защиты PE: ASLR, NX, Control Flow Guard и high-entropy VA. Authenticode certificate table отсутствует.

## 5. Восстановленное представление кода

### 5.1 Entry point

`main_launcher.pyc.1shot.das` содержит 9165 строк. Восстановлены импорты, строки, имена классов/функций и инструкции. Среди видимых компонентов:

- `MainWindow` и PySide6 UI;
- авторизация и session management;
- проверка Npcap и выбор интерфейса;
- game modules: Blockudoku, Hexa Sort, Match-3, Solitaire, Slidris, Tidy Master, Card Duel и другие;
- updater/version manager;
- localization и database manager.

Генерация Python-кода для entry point завершилась access violation внутри экспериментального pycdc. Полное `.das` при этом было сохранено.

### 5.2 Прикладные модули

В дереве `modules` находилось 110 `.pyc`. Обработаны 108; `auth.pyc` и `network.pyc` имеют размер 16 байт и содержат только заголовок без code object.

| Артефакт | Количество |
|---|---:|
| `.1shot.seq` | 109 |
| `.1shot.das` | 109 |
| `.1shot.cdc.py` | 109 |
| `.cdc.py` с Python-подобными определениями/импортами | 94 |
| `.1shot.bcc.win-x64.elf` | 84 |
| Всего output-файлов | 411 |
| Общий размер output | 33,75 МиБ |

Пример результата: `modules/match3/match3_solver.pyc.1shot.cdc.py`. Восстановлены класс `Match3Solver`, сигнатуры методов, строки документации и часть Python-логики. Методы, перенесённые в BCC, представлены вызовами `__pyarmor_bcc_*`; их Python-тело в bytecode отсутствует.

### 5.3 Качество восстановления

- `.das` является основным достоверным представлением для Python code objects.
- `.cdc.py` удобнее для чтения, но может содержать `# WARNING: Decompyle incomplete`, неверно восстановленные блоки `try/with` и служебные PyArmor markers.
- BCC-функции требуют отдельного native reverse соответствующих `.elf`; декомпиляция Python не может восстановить отсутствующее bytecode-тело.
- Восстановленные файлы нельзя считать готовым исходным проектом и не следует запускать без отдельного аудита.

## 6. Evidence

| ID | Наблюдение | Artifact | Статус |
|---|---|---|---|
| E-001 | Идентичность и SHA-256 образца | `artifacts/input/PNS_MiniGamer.exe` | validated |
| E-002 | PyInstaller/CPython 3.11 и импортная таблица | `artifacts/pe-imports.txt` | validated |
| E-003 | PyArmor runtime `015570` | `pyarmor_runtime.pyd` | validated |
| E-004 | Полное представление entry point | `main_launcher.pyc.1shot.das` | validated |
| E-005 | Python-подобное представление Match3Solver | `match3_solver.pyc.1shot.cdc.py` | validated |

Evidence-файлы: [`work/pns-minigamer-decompile/evidence`](work/pns-minigamer-decompile/evidence).

## 7. Findings

### F-001
- title: приложение упаковано PyInstaller и содержит CPython 3.11 bytecode
- severity: n/a_re
- category: reverse_algo
- status: validated
- evidence_ids: [E-001, E-002]
- location: `PNS_MiniGamer.exe` / CArchive overlay
- impact: нативная декомпиляция одного загрузчика не раскрывает прикладную логику; нужен archive/bytecode workflow
- confidence: high
- remediation: n/a

### F-002
- title: прикладные модули защищены PyArmor 015570 и частично BCC
- severity: n/a_re
- category: reverse_algo
- status: validated
- evidence_ids: [E-003, E-004, E-005]
- location: `main_launcher.pyc`, `PYZ.pyz_extracted/modules`
- impact: большая часть структуры и Python bytecode восстановлена, но тела 84 BCC-компонентов требуют native analysis
- confidence: high
- remediation: n/a

### F-003
- title: Python-подобный source является частичным представлением
- severity: n/a_re
- category: other
- status: validated
- evidence_ids: [E-004, E-005]
- location: `artifacts/pyarmor-unpacked/**/*.1shot.cdc.py`
- impact: `.cdc.py` подходит для навигации и понимания, но не является проверенно исполняемым исходником; `.das` остаётся источником истины
- confidence: high
- remediation: сверять критические участки с `.das`; BCC исследовать отдельно

## 8. Path

### P-001
- title: путь от PE к представлению прикладного кода
- path_type: solve
- start: `PNS_MiniGamer.exe`
- goal: статическое представление Python application logic
- steps:
  1. action: зафиксировать размер и SHA-256 — evidence: E-001 — finding: F-001
  2. action: определить PE/PyInstaller/CPython и извлечь CArchive/PYZ — evidence: E-002 — finding: F-001
  3. action: определить PyArmor runtime и статически расшифровать code objects — evidence: E-003 — finding: F-002
  4. action: сформировать `.das`, `.cdc.py` и BCC fragments — evidence: E-004, E-005 — finding: F-002, F-003
- residual_risks: экспериментальная декомпиляция Python 3.11 и отсутствующие Python-тела BCC-функций

```mermaid
flowchart LR
    A[PNS_MiniGamer.exe] --> B[PyInstaller CArchive]
    B --> C[PYZ / Python 3.11 pyc]
    C --> D[PyArmor 015570 static decrypt]
    D --> E[Accurate .das]
    D --> F[Experimental .cdc.py]
    D --> G[BCC native .elf]
```

## 9. Инструменты и воспроизводимость

| Инструмент | Версия/commit | Назначение |
|---|---|---|
| `pyinstxtractor-ng` | `1ed86ccc575cf10a42454a217e72540adf359f2e` | CArchive/PYZ extraction |
| `xdis` | `6.3.0` | Python 3.11 bytecode disassembly fallback |
| `pycdc` | `b4289760970dbc399684f1e155ec6d1ea1cc787e` | Python-like source generation |
| `Pyarmor-Static-Unpack-1shot` | `e64b5a288a1161862196e473fe40ea691205b58e` | static PyArmor decryption/disassembly |
| Visual Studio Build Tools | MSVC 19.44 | local builds |

SHA-256 статически извлечённого runtime:

```text
76551A23B52CAE1D1BC87423FFA8581BF9FAD93F7246069423DEB4D75B6D6B13
```

SHA-256 локально собранного `pyarmor-1shot.exe`:

```text
B4C3830B457FF325BCCFDC8B912D3991324AFB278152BF9FBD84C724A5D5BE40
```

Точные команды и последовательность зафиксированы в [`work/pns-minigamer-decompile/timeline.md`](work/pns-minigamer-decompile/timeline.md) и Evidence-записях. Динамический анализ не выполнялся.

## 10. Остаточные ограничения

1. Для BCC-native fragments требуется отдельный scope и native reverse; это не входило в текущую задачу.
2. Встроенные `PNS_MiniGamer_Updater.exe`, `npcap-1.87.exe` и `pns_minigamer.db` не анализировались.
3. Kaspersky реагировал на извлечённый `pyarmor_runtime.pyd`; широкие исключения и обход защит не создавались.
4. Отключённую пользователем антивирусную защиту следует включить после завершения работы с артефактами.

## 11. Owner/offline source milestone (2026-11-13)

После явного подтверждения статуса правообладателя создан отдельный исходный проект [`reconstructed`](reconstructed). Это clean source reconstruction, а не патч исходного EXE: recovered bytecode, PyArmor runtime, BCC ELF, секреты и удалённые auth-клиенты в проект не копировались.

Реализовано:

- локальный `OwnerAccessPolicy` без аккаунта, подписки, HWID и сетевой проверки;
- каталог девяти найденных игр с явным `implemented` status;
- Blockudoku: модель 9×9, фигуры, одновременная очистка линий/3×3, детерминированный поиск, JSON CLI и GUI;
- Solitaire: восстановленная adjacency/DFS/deck/blocker heuristic, JSON CLI и GUI;
- owner/offline MainWindow и отключённые remote sync/update services;
- строгий входной JSON, отклоняющий auth/subscription fields.

Проверка:

| Проверка | Результат |
|---|---|
| Python unittest | 21/21 passed |
| Blockudoku JSON CLI | optimal, exhausted |
| Solitaire JSON CLI | sequence `[1, 2]`, optimal |
| Qt offscreen smoke | MainWindow, enabled/disabled registry states passed |
| Visible GUI | запущен как tracked session process |

GUI-зависимости изолированы в `reconstructed/.venv` и установлены из проверенных Windows x64 wheel:

```text
shiboken6==6.12.0
SHA-256 A1906CB8116869178C64B6BAB52623BBC8B4CEED7B30BFC3C9AA0F6E67F6438E

PySide6-Essentials==6.12.0
SHA-256 C9A95102AA23C1F86516A30D5A9BE37552D324EEE7E567EB7508973F1218CB42
```

Семь игр остаются `implemented=false`: Hexa Sort, Slidris/Gem Master, Water Sort, 3 Image, Tidy Master, Card Duel и Match-3. Их нельзя считать восстановленными до переноса и проверки неполных/BCC-native контрактов.

## 12. Owner/offline source milestone M2

После M1 дополнительно реконструированы и проверены три самостоятельных offline core:

- classic Match-3: adjacent swaps, matches, 4/5/L-T bonuses, cascades и gravity без refill/boosters;
- Water Sort: top-color runs, capacity-aware moves, DFS, timeout/node limit и state-cycle detection;
- Matching Master: known tiles, explicit blocker graph, buffer 7, triple clearing и transposition DFS без screenshot/OABB inference.

Итог M2: пять из девяти registry games имеют реальные core/CLI/GUI реализации; `38/38` тестов проходят. Hexa Sort, Slidris, Tidy Master и Card Duel остаются `implemented=false`, поскольку их ключевые контракты находятся в BCC-native коде или зависят от отсутствующей логики. Формальный M2-срез: [`work/pns-minigamer-decompile/report/owner-m2.md`](work/pns-minigamer-decompile/report/owner-m2.md).

## 13. Npcap Matching Master validation

На одном явно выбранном физическом интерфейсе выполнен ограниченный пассивный capture игрового TCP flow с server port `8013`. Raw PCAP, endpoint addresses, cookies, токены и полный payload не сохранялись. In-memory parser подтвердил plaintext JSON `cards` contract и сохранил только allowlisted tile fields.

Получен снимок 180 cards: 179 field и 1 buffer; 45 покрытых tiles пока имеют `configId=0`. По восстановленному blocker-rule построен derived snapshot. Он корректно имеет `solver_ready=false` и требует повторного снимка после раскрытия неизвестных плиток. Capture/parser/GUI integration проверены в полном suite `57/57`. Подробности без чувствительных endpoint-данных: [`work/pns-minigamer-decompile/report/npcap-matching-master.md`](work/pns-minigamer-decompile/report/npcap-matching-master.md).

## 14. Matching Master assistant-only mode

Partial planner учитывает buffer capacity 7, автоматическое удаление троек и explicit blocker graph. Неизвестные `configId=0` никогда не выбираются: planner выдаёт только ручные шаги до первого раскрытия и требует sanitised recapture. Управление игрой, автоматические клики, injection и отправка пакетов отсутствуют.

На текущем снимке рассчитаны три ручных нажатия в одной стопке `(x=11, y=12)`: IDs `108 → 20 → 10`, после чего раскрывается `id=163`. Suite: `61/61`. Подробности: [`work/pns-minigamer-decompile/report/matching-assistant.md`](work/pns-minigamer-decompile/report/matching-assistant.md).

## 15. Matching Master terminal progress correction

Короткая стратегия из раздела 14 superseded: пользователь уточнил, что цель — максимально продвинуться по всем известным плиткам до отсутствия дальнейших известных ходов, а не остановиться на первом раскрытии.

Исправленный bounded search нашёл terminal branch из 62 ручных ходов с final buffer length 6. В конце раскрыты unknown IDs `17, 87, 97, 103, 163`, после чего требуется новый sanitised capture. Перебор остановлен лимитом времени после примерно 57k состояний, поэтому global optimum не заявляется (`search_complete=false`). GUI показывает путь по одному ручному шагу; automation и packet transmission отсутствуют. Suite: `63/63`. Подробности: [`work/pns-minigamer-decompile/report/matching-assistant-terminal.md`](work/pns-minigamer-decompile/report/matching-assistant-terminal.md).

## 16. Matching Master visual board

Owner GUI использует QGraphicsScene для отображения captured board по `(x,y,pos)`. Unknown tiles серые, buffer вынесен отдельно, текущий ручной шаг подсвечен зелёным, будущие — оранжевым, выполненные — приглушены. Вкладка «Доска» является основной, JSON оставлен только для диагностики. Навигация не управляет основной игрой и не отправляет пакеты. Подробности: [`work/pns-minigamer-decompile/report/matching-visualization.md`](work/pns-minigamer-decompile/report/matching-visualization.md).

## 17. Readable board and in-GUI passive rescan

После usability-проверки диагностические `id/pos` удалены с поверхности плиток: отображается только крупный `configId`/`?`, и только для доступных верхних плиток. Текущий ручной ход выделен зелёным, выполненные приглушены; будущий маршрут не создаёт визуальный шум. В GUI добавлен явно запускаемый 15-секундный passive Npcap rescan с sanitised cards-only output, без PCAP, TLS keys, автоматического управления игрой или отправки пакетов. Подробности: [`work/pns-minigamer-decompile/report/matching-readable-capture-ui.md`](work/pns-minigamer-decompile/report/matching-readable-capture-ui.md).

## 18. Matching Master outcome states

Planner различает `full_solution`, `recapture_required`, `search_incomplete` и `no_solution`. Последний статус не используется при timeout/node limit и означает завершённый terminal search без возможности снять все плитки. Unknown tiles пропускаются, пока существуют другие известные ходы; новый sniff запрашивается только после исчерпания известных веток. Полностью пустое поле с unmatched buffer не считается решением. Suite: `64/64`. Подробности: [`work/pns-minigamer-decompile/report/matching-outcomes.md`](work/pns-minigamer-decompile/report/matching-outcomes.md).

## 19. Matching Master JIT search

Hash-verified NumPy 2.5.4, llvmlite 0.50.0 и Numba 0.68.1 установлены только в project venv. Bitmask и десять deterministic JIT strategy variants повысили результат retained snapshot с 48 до 75 ходов; JIT обработал 20 млн состояний за 18,1 секунды. Reference screenshot имеет другое состояние (`165/128/37` против retained `195/141/54`), поэтому сравнение с 81 ходом требует нового full-window latest snapshot. Suite: `66/66`, `pip check` passed. Подробности: [`work/pns-minigamer-decompile/report/matching-jit-search.md`](work/pns-minigamer-decompile/report/matching-jit-search.md).

## 20. Matching Master transposition table

После подтверждения одинакового snapshot `195/141/54` в JIT DFS добавлены 128-bit state hash и transposition pruning по recovered design. Результат вырос с 75 до 84 ходов при 10 млн состояний и 19,9 секунды, превысив reference 81. Поиск работает в QThread и не блокирует visual assistant. Маршрут остаётся heuristic и не заявляется global optimum. Подробности: [`work/pns-minigamer-decompile/report/matching-transposition-search.md`](work/pns-minigamer-decompile/report/matching-transposition-search.md).

## 21. Screenshot tile crop editor

В Matching Master GUI добавлен локальный редактор нарезки screenshot: пользователь вручную выделяет по одной плитке для `configId 1–16`, preview проверяет crop и сохраняет `01.png…16.png`. Исходный screenshot не копируется. Board и buffer автоматически используют PNG atlas, сохраняя `?` для unknown, зелёную рамку текущего хода и opacity blocked/completed tiles. Numeric fallback остаётся для отсутствующих иконок. Suite: `68/68`. Подробности: [`work/pns-minigamer-decompile/report/matching-tile-crop-editor.md`](work/pns-minigamer-decompile/report/matching-tile-crop-editor.md).

## 22. Transparent current-step outline

Current-step hint вынесен в отдельный прозрачный `NoBrush` overlay: зелёное обрамление остаётся, но background rectangle больше не поднимается поверх PNG. Изображение текущей плитки сохраняет opacity 1.0 и полностью читается. Подробности: [`work/pns-minigamer-decompile/report/matching-transparent-highlight.md`](work/pns-minigamer-decompile/report/matching-transparent-highlight.md).

## 23. Укладчик блоков assistant M1

Создан отдельный Blockudoku-модуль: динамическое поле 9×9, recovered shape catalog 1–63/111, special ID normalization, XY/RC калибровка, passive capture controller и графический assistant с ручной пошаговой подсветкой. Nested JSON parser сохраняет authoritative board между pieces-only events и исключает sensitive envelope fields. Текущий live flow пока не выдал `blockMap`, поэтому capture/axis integration честно остаётся pending; данные не угадываются. Suite: `80/80`. Подробности: [`work/pns-minigamer-decompile/report/blockudoku-assistant-m1.md`](work/pns-minigamer-decompile/report/blockudoku-assistant-m1.md).

## 24. Tetromino Master continuous listener correction

Правообладатель уточнил mapping: internal `blockudoku` module является Tetromino Master; Block Stacker относится к отдельному Hexa Sort направлению. Добавлен непрерывный пользовательский listener для явно выбранного PC или LDPlayer exact flow на server port 8013, с выбором Ethernet 3/Ethernet 4, reconnect supervisor, bounded incremental parser, Win32 Job-owned TShark/dumpcap tree и async revision-aware solver. Pieces-only event не считается актуальным полем. `120/120` offline tests passed; live continuous capture при проверке не запускался. Подробности: [`work/pns-minigamer-decompile/report/tetromino-continuous-listener.md`](work/pns-minigamer-decompile/report/tetromino-continuous-listener.md).

## 25. LDPlayer listener diagnostic fix

Real discovery подтвердил exact `Ld9BoxHeadless.exe:8013` flow через Ethernet 3. Managed Job-host запускается корректно; короткие diagnostics не получили Tetromino event, поэтому GUI теперь отдельно показывает packets/events и рекомендует стартовать listener до входа в уровень. Добавлен bounded binary-prefix resync по recovered parser behavior без ослабления 4096-byte/object/flow limits. Suite: `121/121`. Подробности: [`work/pns-minigamer-decompile/report/tetromino-ldplayer-listener-fix.md`](work/pns-minigamer-decompile/report/tetromino-ldplayer-listener-fix.md).

## 26. Persistent PC and LDPlayer Tetromino listener

Windows TCP ownership discovery supports simultaneous allowlisted `game.exe` and `Ld9BoxHeadless.exe` flows. User selects one source explicitly; LDPlayer NAT defaults to Ethernet 3. Continuous capture follows only that source's exact tuple across reconnects, runs in a Job-owned process tree and updates packet/event counters. Bounded incremental parsing, stale-board invalidation and revision-aware async auto-solve are retained. `121/121` tests pass. Подробности: [`work/pns-minigamer-decompile/report/tetromino-pc-ldplayer-continuous.md`](work/pns-minigamer-decompile/report/tetromino-pc-ldplayer-continuous.md).

## 27. Tetromino no-redraw diagnosis

Независимый exact-flow diagnostic подтвердил работающий continuous capture tree и корректную остановку TShark/dumpcap. Board не обновлялся потому, что packets увеличивались при `events=0`: полного `blockMap/blockBaseDtoMap` события в окне не было. Parser получил bounded binary-prefix resync, а GUI теперь явно предлагает оставить listener активным и нажать game Refresh/re-enter level. Старый snapshot не выдаётся за новое событие. Подробности: [`work/pns-minigamer-decompile/report/tetromino-no-redraw-diagnosis.md`](work/pns-minigamer-decompile/report/tetromino-no-redraw-diagnosis.md).

## 28. Tetromino local field tracking

Network может отправлять только новые фигуры без текущего `blockMap`. Для такого режима добавлено явное локальное tracking: кнопка «Шаг выполнен» применяет только подтверждённый пользователем solver move и очистки; после завершения набора следующий pieces-only event заменяет фигуры поверх этого поля. Для рассинхронизированного уровня доступен кликабельный редактор 9x9 и «Подтвердить текущее поле». Без явного подтверждения stale board остаётся заблокированным. Suite: `121/121`. Подробности: [`work/pns-minigamer-decompile/report/tetromino-local-field-tracking.md`](work/pns-minigamer-decompile/report/tetromino-local-field-tracking.md).

## 29. Tetromino outbound placement tracking

Exact bidirectional diagnostic обнаружил клиентский placement schema `battleId,row,col`. Production listener теперь пассивно читает оба направления одного tuple, отбрасывает `battleId` и сохраняет только bounded row/col. Наблюдённый ход автоматически применяется только при совпадении с текущей рекомендацией с проверкой 0/1-based и перестановки осей; любое несовпадение требует ручной синхронизации. Suite: `125/125`. Подробности: [`work/pns-minigamer-decompile/report/tetromino-outbound-placement.md`](work/pns-minigamer-decompile/report/tetromino-outbound-placement.md).

## 30. Tetromino confirmed board persistence

Подтверждённое пользователем поле теперь атомарно сохраняется как sanitised occupancy-only state и загружается до pieces-only snapshot после перезапуска. Совпавший outbound row/col автоматически применяет рекомендованную фигуру и очистки; несовпадение удаляет сохранённое поле. Файл не содержит payload, endpoints, battleId или auth/session data. Suite: `125/125`. Подробности: [`work/pns-minigamer-decompile/report/tetromino-confirmed-board-persistence.md`](work/pns-minigamer-decompile/report/tetromino-confirmed-board-persistence.md).

## 31. Tetromino pieces-only board preservation

Исправлена GUI-ветка, которая обнуляла confirmed-board override перед отрисовкой pieces-only event. Новые фигуры теперь сразу отображаются поверх persisted last-confirmed поля; solver остаётся заблокированным до явного carry/manual confirmation. Suite: `126/126`. Подробности: [`work/pns-minigamer-decompile/report/tetromino-pieces-only-board-preservation.md`](work/pns-minigamer-decompile/report/tetromino-pieces-only-board-preservation.md).

## 32. Tetromino fragmented piece refill aggregation

Pieces-only refill может приходить несколькими сообщениями по слотам. Добавлен 350ms slot-keyed debounce: события `1/2/3` объединяются в один атомарный набор, а confirmed-board carry потребляется один раз. Повтор слота начинает новое поколение, reconnect/full-state/close очищают pending fragments. Suite: `126/126`. Подробности: [`work/pns-minigamer-decompile/report/tetromino-piece-slot-aggregation.md`](work/pns-minigamer-decompile/report/tetromino-piece-slot-aggregation.md).

## 33. Tetromino immediate event updates and corrections

На 2026-11-15 подтверждены причины задержки новых фигур: подавление одинаковых новых сообщений в controller, возврат только первого состояния из event-array, 350ms debounce в GUI и зависимость от ручного `allow_pieces_carry`. Поздний solver-result также мог возвращать прежний набор фигур.

Уточнение контракта: recovered loader `blockudoku_pythonmonkey.pyc.1shot.das:8181–8212` сбрасывает три слота перед чтением `blockBaseDtoMap`. Это полный текущий **снимок слотов**, не дельта. Отсутствующие слоты становятся пустыми; отсутствующая карта слотов не стирает уже полученные фигуры. Предположение раздела 32/E-027 об обязательном объединении сообщений исправлено.

Новая реализация:

- `TetrominoState` разделяет поле, текущие фигуры и локальный план.
- Каждое новое релевантное сообщение применяется немедленно; TCP-повторы отбрасывает assembler, одинаковое содержимое нового сообщения не подавляется.
- Все элементы `result/content`-массивов передаются по порядку. Поддержанный batch из 32 состояний не теряет первое поле.
- Отсутствующий `passScore` больше не превращается в ноль.
- Сохранённые фигуры видны только как last-known и не становятся актуальными от одного board-only события после запуска.
- Кнопка «Шаг выполнен» удалена. Обновление фигуры и поля не ждёт ручного подтверждения хода.
- Worker получает revision снимка; устаревший результат не изменяет поле, фигуры или подсказку.
- Если включена «Локальная модель поля», исчезновение рекомендованных слотов воспроизводит подсказанные размещения и очистки. Это явно обозначенная **prediction**, основанная на том, что пользователь следует рекомендациям, а не наблюдение реальных координат.
- При отсутствии плана или несовпадении слотов последнее поле остаётся видимым, но не считается синхронизированным. Полный `blockMap` всегда заменяет модель.

Дополнительное исправление: generic `battleId,row,col` **не доказаны** как Tetromino placement. Их production-влияние на поле из разделов 29–30/E-024–E-025 удалено; диагностические кандидаты не подтверждают ход и не сохраняют новое поле.

Проверка: **155/155** synthetic/offscreen tests passed. Независимый read-only review выявил три дополнительных пограничных случая, каждый сначала воспроизведён тестом, затем исправлен. Live capture, установка пакетов и изменение Matching Master не выполнялись. Validation artifact: [`work/pns-minigamer-decompile/notes/tetromino-event-validation.json`](work/pns-minigamer-decompile/notes/tetromino-event-validation.json).

## 34. Actual adapter recovery, reset and uninterrupted solver

На 2026-11-16 живой запуск обнаружил конкретную ошибку транспорта: старый hardcoded Npcap GUID отсутствовал в системе. TShark вернул «Сетевой интерфейс не найден», а downstream parser завершился с кодом 0 и маскировал неудачный захват.

Исправлено в сборке `events-5`:

- Реальные GUID, имена и IPv4 интерфейсов читаются локальным `GetAdaptersAddresses` без запуска программ и без сетевых запросов.
- AUTO выбирает только единственный активный адаптер с точным локальным IP игры; явный отсутствующий GUID и несовпадающий IP отклоняются.
- В GUI есть обновление списка интерфейсов; PC/LDPlayer источники по-прежнему выбираются явно при неоднозначности.
- Diagnostic host сам нормализует stdout и возвращает код TShark; ошибка открытия адаптера не считается успешным пустым захватом.
- «Сбросить данные» очищает только кеш Tetromino, поля/слоты/подсказку и отменяет старый worker. Сброс не объявляет неизвестное игровое поле пустым.
- Одинаковый новый снимок больше не отменяет solver и не удаляет готовую подсказку. Используются отдельная версия входов поиска и неизменяемый input key без счёта/номера события.
- В JSON-вкладке и `captures/tetromino_capture_diagnostics.json` доступны только очищенные типы игровых карт и счётчики decoder; запись ограничена двумя обновлениями в секунду.

Проверено: **204/204** synthetic/offscreen tests passed. Нативное AUTO-сопоставление проверено на реальной Windows и выбрало актуальный Ethernet. Ограниченный 30-секундный capture открылся, получил 8 пакетов и завершился с кодом 0, но JSON Tetromino state в этом окне не передавался. Поэтому реальное получение текущих поля и фигур **ещё не подтверждено**; код не подменяет их выдуманным снимком.

Новые зависимости не устанавливались; Matching Master не менялся; управление игрой, отправка пакетов и raw-PCAP retention отсутствуют. Validation artifact: [`work/pns-minigamer-decompile/notes/tetromino-capture-recovery-validation.json`](work/pns-minigamer-decompile/notes/tetromino-capture-recovery-validation.json).

## 35. Observed Tetromino block DTO wire format

Очищенная диагностика пользователя из `events-6` раскрыла конкретную ошибку нормализатора: `root/content/blockMap` содержит 18 координатных ключей и 18 значений типа `dict`, не бинарную карту 0/1. Координаты содержат 0 и не содержат 9. Четыре реальных состояния были отклонены условием «blockMap values must be boolean occupancy».

В `events-7`:

- DTO-объект в разреженной карте означает наличие блока в проверенной клетке. В нормализованный state попадают только координаты; содержимое объекта полностью отбрасывается.
- Бинарные occupancy-карты по-прежнему принимаются.
- Неподдерживаемый компонент поля больше не скрывает корректные фигуры того же полного JSON; корректное поле не скрывается ошибкой карты слотов.
- Типы последнего поля сохраняются отдельно от поздних pieces-only сообщений.
- Decoder сохраняет только известные коды причины блокировки/отклонения, без сырого текста пакетов.

Проверка: **214/214** tests passed. Offscreen regression пропускает первый TCP-снимок с объектами блоков через controller → state → board renderer, проверяет занятые клетки, три фигуры, их сохранение и включение solver. Новая live-попытка не началась, потому что активного LDPlayer TCP-потока уже не было; фактический redraw новой версии не заявляется проверенным.

Validation artifact: [`work/pns-minigamer-decompile/notes/tetromino-block-dto-validation.json`](work/pns-minigamer-decompile/notes/tetromino-block-dto-validation.json). Matching Master, runtime block DTO values и auth/session данные не изменялись и не копировались.

## 36. Accepted working checkpoint

2026-11-16 получено прямое подтверждение оператора: текущая версия работает; запрошено сохранение результата. Рабочий контрольный этап **Tetromino Master `[events-7]`** принят и записан в проектную память как `tetromino-master.events7-checkpoint`.

Это эксплуатационное подтверждение оператора, а не дополнительная независимая проверка агентом. Последний выполненный offline suite: **214/214**. Для фиксации код, иконки и игровые снимки не менялись; новая установка, live capture и Git-коммит не выполнялись. Historical E-030 и его validation artifact оставлены неизменными.

## 37. Tetromino events-7 runtime pipeline correction

После рабочего checkpoint выявлены связанные дефекты транспорта и состояния: отсутствующий Npcap GUID, маскировка кода ошибки TShark, DTO-объекты в `blockMap`, скрытие корректных фигур ошибкой поля и отмена solver при одинаковом снимке.

Восстановление объединено в `events-7`:

- актуальные Npcap-интерфейсы читаются через Win32 и сопоставляются с точным локальным IP игры;
- diagnostic host возвращает фактический exit code TShark;
- DTO block values не копируются, а отмечают только проверенные координаты;
- field/piece maps валидируются независимо;
- одинаковый puzzle input не отменяет worker и не стирает готовый результат;
- сброс очищает только Tetromino cache и не объявляет неизвестное поле пустым;
- постоянная диагностика хранит только типы карт и безопасные причины отклонения.

Проверка: **214/214** synthetic/offscreen tests passed. Validation artifact: [`work/pns-minigamer-decompile/notes/tetromino-events7-runtime-fix.json`](work/pns-minigamer-decompile/notes/tetromino-events7-runtime-fix.json). Post-fix live redraw не проверен: при попытке отсутствовал активный LDPlayer flow `:8013`; фильтр не расширялся.

## 38. Tetromino events-7 live validation

2026-11-17 оператор выполнил post-fix проверку с активным LDPlayer. Runtime `events-7` получил и сохранил полный sanitised state:

- decoder: `json_frames=7`, `game_events=1`, `full_states=1`;
- `rejected_states=0`, blocked/gap/prefix/field/piece errors — `0`;
- `board_current=true`, источник поля `network`, 27 занятых клеток;
- `pieces_current=true`, слоты `1/2/3`, shapes `23/18/14`;
- unknown shapes и validation issues отсутствуют;
- sanitised state, confirmed occupancy и diagnostic metadata записаны локально.

После live-проверки повторно пройден полный suite: **214/214**. Это закрывает ранее отмеченное ограничение разделов 35 и 37: фактическая post-fix перерисовка поля и фигур теперь подтверждена runtime-состоянием. Validation artifact: [`work/pns-minigamer-decompile/notes/tetromino-events7-live-validation.json`](work/pns-minigamer-decompile/notes/tetromino-events7-live-validation.json).

Raw payload, DTO block values, endpoints и auth/session данные в validation artifact не включены. Matching Master не менялся; программа не выполняет клики и не отправляет игровые пакеты.

## 39. Matching Master capture lifecycle fix

2026-11-17 исправлен отдельный дефект Matching Master: controller всё ещё использовал удалённый hardcoded Npcap GUID и запускал TShark напрямую. Процесс завершался почти сразу, а кнопка возвращалась без точной причины.

Новый controller использует Win32-перечисление адаптеров, сопоставление с локальным IP игрового процесса, явный Auto/PC/LDPlayer источник, один exact server-to-client tuple и Job-owned Python host с duration 15 секунд. GUI отображает старт, активное окно, код ошибки и отсутствие snapshot; Stop/close ожидают собственное дерево процессов. Snapshot cards публикуется только после успешного завершения окна.

Проверка: **218/218** full tests passed, включая 4 lifecycle-теста поддельного QProcess. Ограниченный live check удерживал процесс всё 15-секундное окно и завершился штатно, но получил 0 пакетов, поэтому фактическое получение нового cards snapshot остаётся pending. Validation artifact: [`work/pns-minigamer-decompile/notes/matching-capture-lifecycle-fix.json`](work/pns-minigamer-decompile/notes/matching-capture-lifecycle-fix.json).

## 40. Matching Master runtime acceptance

2026-11-17 оператор подтвердил работу исправленной функции Matching Master capture. Эксплуатационное подтверждение закрывает pending-пункт о получении cards snapshot после lifecycle fix. Предшествующая offline-проверка остаётся **218/218**.

Для фиксации подтверждения код, solver, иконки и игровые снимки не менялись; дополнительный agent-run capture, установка пакетов и Git-коммит не выполнялись. Validation artifact: [`work/pns-minigamer-decompile/notes/matching-capture-runtime-validation.json`](work/pns-minigamer-decompile/notes/matching-capture-runtime-validation.json).

## 41. Tetromino fragmented refill events-8

Fresh runtime state showed a confirmed mismatch: the saved Tetromino snapshot contained only slot 3 / shape 37 after six successfully parsed game events, while the game displayed three new figures. Server refill is therefore fragmented across slot events in this runtime path.

Earlier score-only merging was insufficient: it could mix an old residual slot with a new generation or fail a direct three-old-to-three-new refill. In `events-8` the controller tags only a short 750ms disjoint slot series with one batch ID. State merges only inside that explicit group; overlap/later arrival starts a new generation. A direct refill applies all remaining recommended old slots exactly once, then subsequent fragments add new figures without resetting the projected field. Network-authoritative fields remain authoritative during fragmented initial deals. Reconnect and invalid piece maps clear batch state.

Tests cover direct `3→1→2→3`, old residual slot plus same-score refill, same-shape/new-score generation, empty/unknown snapshots, fragmented initial deal, reconnect and stale worker rejection. Full suite: **230/230** passed.

A 30-second bounded post-fix event trace captured 10 packets but no Tetromino event, so actual refill behavior of `events-8` remains pending runtime verification. Validation artifact: [`work/pns-minigamer-decompile/notes/tetromino-events8-refill-validation.json`](work/pns-minigamer-decompile/notes/tetromino-events8-refill-validation.json). Matching Master was not modified; no raw PCAP, packet transmission or game control was used.

## 43. Tetromino events-9 refill state model

Runtime evidence from `events-8` showed only slot 3 after six decoded events while the game displayed three new figures. The revised model moves fragment grouping to the controller: one batch ID is assigned only to disjoint slot messages arriving within 750ms and sharing the score. State merges only that explicit generation. Later/overlapping slots and reconnects start a new generation.

Each slot event updates the visible figures immediately. A direct 3-old-to-3-new refill applies the still-recommended old placements once, then accumulates the new fragments without resetting the projected field. The manual «Шаг выполнен» gate is absent. Authoritative `blockMap` always replaces prediction. Generic battle row/col traffic cannot mutate Tetromino.

Independent review findings for network-field preservation, old residual slots, reconnect isolation and piece-map batch clearing are covered by regression tests. Full suite: **230/230**. Validation artifact: [`work/pns-minigamer-decompile/notes/tetromino-events9-server-model.json`](work/pns-minigamer-decompile/notes/tetromino-events9-server-model.json). Actual next-refill behavior still requires runtime verification after restarting `events-9`.

## 42. Tetromino events-8 batch-boundary hardening

Independent read-only review of the first refill fix found additional generation boundaries: score-only merging could combine an old residual slot with a new generation, fragmented initial figures could invalidate an authoritative network field, piece-map errors left the old merge cache, and reconnect could mix sessions.

The production controller now assigns `piece_batch_id` only to disjoint slot fragments received within a bounded 750ms interval and the same score. State merges only that ID. Overlap, timeout, reconnect or source change starts a new generation. A direct refill applies all still-recommended old slots once, while later fragments in the same batch add figures without resetting the projected field. Empty/unknown snapshots and map errors clear batch state. Reconnect clears runtime state and its Tetromino cache. Unverified generic `battleId,row,col` traffic cannot modify the board.

Full suite: **230/230** passed. A bounded post-fix trace captured packets but no Tetromino event, therefore actual next-refill verification remains pending. Validation artifact: [`work/pns-minigamer-decompile/notes/tetromino-events8-batch-boundary-validation.json`](work/pns-minigamer-decompile/notes/tetromino-events8-batch-boundary-validation.json).

## 44. Tetromino events-9 event-driven state

Read-only audit of the recovered loader confirmed that `blockBaseDtoMap` is a full snapshot of the three current slots: the original resets all three entries before filling listed slots. `events-9` therefore removes controller content suppression, first-event-only list handling, GUI debounce and the manual «Шаг выполнен» gate. TCP retransmissions remain sequence-suppressed, but an identical fresh message emits normally.

All supported `result/content` events are delivered in wire order; batches of 31–32 states keep the initial board. Missing slots clear immediately, while absence of a piece map does not clear current figures. Cached slots remain visible but non-current until a live snapshot. Solver validity uses immutable puzzle inputs, so score/revision-only updates do not cancel a running or ready result and late workers cannot restore previous figures.

An optional local recommendation model is explicitly marked as prediction and assumes the user follows shown placements. Authoritative `blockMap` always replaces it. Generic battle `battleId,row,col` does not modify Tetromino. The latest 32 sanitised event summaries are retained locally for runtime diagnosis without payload or endpoints.

Full suite: **230/230**. Validation artifact: [`work/pns-minigamer-decompile/notes/tetromino-events9-event-driven-validation.json`](work/pns-minigamer-decompile/notes/tetromino-events9-event-driven-validation.json). Actual next-refill runtime validation remains pending.

## 45. Tetromino events-10 fail-safe field

Runtime state from `events-9` contained `board_source=prediction` and `board_model_current=true` when the operator reported an extra occupied square. The assistant had applied the suggested placement to its local model, while the actual user placement differed. Without confirmed placement coordinates this prediction cannot be game truth.

In `events-10` the recommendation field model is disabled by default. Pieces-only events update figures but never mutate geometry. Old prediction cache is rejected and removed at startup, and predicted boards are not saved as confirmed occupancy. The solver highlight remains a graphics overlay only. By default geometry changes only from a server `blockMap` or explicit manual field synchronization. Experimental prediction remains opt-in and clearly labelled.

Full suite: **229/229**. Validation artifact: [`work/pns-minigamer-decompile/notes/tetromino-events10-failsafe-field.json`](work/pns-minigamer-decompile/notes/tetromino-events10-failsafe-field.json). Actual first-move behavior after restarting events-10 remains pending runtime verification.

## 47. Tetromino events-12 passive screen synchronization

Traffic inspection established that server messages do not provide confirmed placement geometry after every move. Consequently, fields cannot be updated exactly from piece-slot changes alone when the user places a figure differently from the recommendation. Recommendation-based geometry remains disabled by default.

`events-12` adds a fail-safe visual source: exactly one allowlisted PC or LDPlayer window is captured to memory, the user selects the 9×9 board rectangle, classification produces an editable preview, and only the confirmed board enters the solver. Calibration stores only normalized rectangle and empty/occupied RGB prototypes. The source screenshot is never written.

Core validates image sizes/buffers, finite calibration data and strict JSON. Generic first-run detection marks low-confidence cells ambiguous; confirmed labels train prototypes for subsequent hue changes. GUI supports saved calibration, manual correction and atomic state/profile JSON. A real allowlisted LDPlayer window was read in memory at 438×684 (`898776` RGB bytes) without screenshot persistence.

Full suite: **242/242**. Validation artifact: [`work/pns-minigamer-decompile/notes/tetromino-events12-screen-sync.json`](work/pns-minigamer-decompile/notes/tetromino-events12-screen-sync.json). First interactive calibration and post-move resync remain pending. Matching Master was not modified; no clicks or packet transmission were added.

## 48. Tetromino events-13 traffic-only mode

Правообладатель отклонил screen/manual synchronization и потребовал единственный источник истины — пассивный трафик. Screen classifier/dialog/tests, ручной editor, загрузка сохранённого поля и prediction controls удалены из рабочего Tetromino GUI. Historical E-043 остаётся неизменяемой записью реализованного, но затем отклонённого этапа.

`events-13` всегда начинает с неизвестного пустого локального состояния. `blockBaseDtoMap` немедленно заменяет текущий снимок слотов; отсутствующие слоты очищаются. `blockMap` немедленно заменяет геометрию. Pieces-only event показывает новые фигуры, но блокирует solver до следующего server full-state. Board-only full-state сохраняет текущие live-фигуры. Auto-solve запускается только когда поле и фигуры актуальны по сетевым событиям.

Reset, source change and reconnect clear only Tetromino runtime. Matching Master data remains untouched. Full suite: **221/221**. Validation artifact: [`work/pns-minigamer-decompile/notes/tetromino-events13-traffic-only.json`](work/pns-minigamer-decompile/notes/tetromino-events13-traffic-only.json). Live enter/place/full-state loop of events-13 remains pending.

## 49. Tetromino events-13 final traffic-only cleanup

The initially added events-12 screen classifier/calibration and all manual field controls were subsequently rejected by the operator. In the final events-13 source tree these modules, dialogs and tests are physically removed. No working GUI path can capture a screen, load a previously saved field or edit occupied cells manually.

Tetromino starts empty. Only live `blockBaseDtoMap` updates slots and only live `blockMap` updates board geometry. A pieces-only event displays figures but blocks solver until the next current full-state; a board-only full-state preserves current live figures. Source change, reset and reconnect clear only Tetromino runtime and never touch Matching Master.

Full suite after physical removal: **224/224**. Validation artifact: [`work/pns-minigamer-decompile/notes/tetromino-events13-traffic-only-final.json`](work/pns-minigamer-decompile/notes/tetromino-events13-traffic-only-final.json). The final live enter/place/full-state/autosolve cycle remains pending because an older GUI process was still running during validation.

## 50. Tetromino events-15 actual placement tracking

Traffic-only runtime still had one gap: after a placement the server sent a pieces-only snapshot before the next full `blockMap`, so the visible board remained last-known. An owner-approved bidirectional exact-flow trace identified the Tetromino client schema: a 16-byte binary prefix followed by JSON with `blockMapKey`, `coord` and `holderId`. Observed examples included slot 2 at `6_8` and slot 1 at `8_6`. `holderId` is discarded.

`events-15` passively parses only this confirmed schema. `blockMapKey` selects the current piece slot and `coord` is interpreted with the selected blockMap axis order as zero-based. The piece is validated and applied immediately, including simultaneous row/column/3x3 clears; the used slot is removed and solver can recalculate remaining figures. A subsequent server `blockMap` remains authoritative and replaces local placement state. Generic `battleId,row,col` JSON remains ignored.

Full suite: **231/231**. Validation artifact: [`work/pns-minigamer-decompile/notes/tetromino-events15-placement-tracking.json`](work/pns-minigamer-decompile/notes/tetromino-events15-placement-tracking.json). Production-build live redraw after restart remains pending. No packets are sent and no holderId/raw payload/PCAP is retained.

## 51. Tetromino events-15 accepted runtime checkpoint

2026-11-19 оператор подтвердил выбранный вариант Tetromino Master и запросил сохранение результата. Рабочий checkpoint `events-15` записан в project memory как `tetromino-master.events15-checkpoint`.

Принятый контракт: server `blockMap` является authoritative field; server `blockBaseDtoMap` заменяет slots; client `blockMapKey/coord` немедленно применяет фактически использованную фигуру, очистки и удаление слота; следующий server field корректирует локальное состояние. `holderId` и raw payload не сохраняются. Screen/manual synchronization, prediction, game control и packet transmission отсутствуют.

Acceptance не является новым независимым capture: код и runtime-снимки при фиксации не менялись. Предыдущая offline-проверка — **231/231**. Validation artifact: [`work/pns-minigamer-decompile/notes/tetromino-events15-runtime-acceptance.json`](work/pns-minigamer-decompile/notes/tetromino-events15-runtime-acceptance.json).

## 47. Tetromino events-12 passive screen synchronization

Traffic inspection established a hard boundary: server events provide current slots and occasional full fields, but no confirmed placement geometry after every move. Unverified generic `battleId,row,col` cannot be used as Tetromino truth. Recommendation-based geometry was disabled by default in events-10 because it could create cells absent from the game.

`events-12` adds a fail-safe visual source. The program locates exactly one allowlisted PC or LDPlayer window, captures it only in memory, and requires the user to select the 9×9 board rectangle. Classification produces an editable preview with confidence/ambiguous-cell information. Only after confirmation does the board replace the local field and enable solver. Calibration stores normalized rectangle and empty/occupied feature prototypes; screenshots are never written.

Core classification handles strict image/calibration bounds, generic first-run guesses and trained prototypes. GUI supports PC/LDPlayer source selection, saved calibration, manual correction and atomic state/calibration JSON. A real allowlisted LDPlayer window was read into memory (`438×684`, `898776` RGB bytes), without screenshot persistence.

Full suite: **242/242**. Validation artifact: [`work/pns-minigamer-decompile/notes/tetromino-events12-screen-sync.json`](work/pns-minigamer-decompile/notes/tetromino-events12-screen-sync.json). First interactive calibration and post-move resync remain pending. Matching Master was not modified; no game control, clicks or packet transmission were added.

## 46. Tetromino events-11 live snapshot validation

2026-11-17 оператор запустил `events-11` на активном LDPlayer-потоке. Persisted diagnostics подтвердили `json_frames=52`, `game_events=17`, `full_states=9`, отсутствие rejected states, field/piece errors и TCP gaps. Текущее поле имеет источник `network`, 20 занятых клеток и `board_current=true`; текущий снимок фигур содержит slot 3 / shape 35.

Sanitised event trace подтвердил реальные полные снимки слотов и refill-циклы, включая `[1,3] → [3] → [1,2,3]`, затем уменьшение слотов по мере размещений и следующие полные выдачи. Это подтверждает snapshot-семантику recovered loader и отказ от искусственного batch merging.

Validation artifact: [`work/pns-minigamer-decompile/notes/tetromino-events11-live-validation.json`](work/pns-minigamer-decompile/notes/tetromino-events11-live-validation.json). Raw payload, endpoints, DTO values и auth/session data не включены. Matching Master не менялся; программа не выполняет клики и не отправляет игровые пакеты.

## 45. Tetromino events-10 fail-safe field

Runtime state from `events-9` showed `board_source=prediction` and `board_model_current=true` when the operator reported an extra occupied square after the first move. The assistant had applied the suggested placement to its local model, but the actual user placement differed. Without confirmed coordinates this prediction cannot be treated as game state.

In `events-10` the recommendation field model is disabled by default. Pieces-only events update current figures but never mutate board geometry. Old prediction cache is ignored and removed on startup, and prediction is not written as confirmed occupancy. The green solver suggestion remains a graphics overlay only. By default, only a server `blockMap` or explicit manual field synchronization changes geometry. The experimental model remains opt-in and visibly labelled.

Full suite: **232/232**. Validation artifact: [`work/pns-minigamer-decompile/notes/tetromino-events10-failsafe-field.json`](work/pns-minigamer-decompile/notes/tetromino-events10-failsafe-field.json). Actual first-move behavior after restarting `events-10` remains pending runtime verification.

## 52. Block Stacker: монитор данных stage-1 (2026-11-20)

**Готов монитор, не solver. Live capture Block Stacker на этом этапе не выполнялся.** В registry `hexa_sort` теперь имеет независимый `monitor_available=true`, но сохраняет `implemented=false`. Для Puzzles & Survival кнопка «Открыть монитор данных» открывает настоящее отдельное окно без автоматического захвата; Puzzles & Conquest и Ant Legion этим монитором не поддерживаются. Принятые исходники Tetromino `events-15` и Matching Master не менялись. Scope остаётся [authorized_target_only](work/pns-minigamer-decompile/scope.md).

Модель сохраняет полный шестипольный DTO: `cards`, `cells`, `score`, `waits`, `refreshs`, `lockScoreCells`; дополнительно допускается `lockScoreCards`. Поле имеет 35 hex-клеток. Слои сохраняются строго в исходном JSON-порядке, включая `count=0`; `layer_order="unconfirmed"` и `solver_ready=false` не допускают считать визуализацию доказанной игровой логикой. Семантика `cards` как подмножества `cells`, scoring и merge-target не угадываются.

Контролируемый capture запускается только после подтверждения конкретного источника и адаптера. Перед запуском повторно проверяются tuple и адаптер; изменение требует нового подтверждения. Controller проверяет каждый входящий tuple, использует существующий Job-owned host с server source port 8013 и останавливается при блокировке parser. Stop/close завершают только своё дерево. Новый capture не загружает прежний DTO; после Stop или ошибки последний снимок обозначен как неактуальное поле. Сохраняется только атомарно записанный allowlisted `captures/block_stacker_latest.json`, без PCAP, полного payload и auth/session extras.

Проверка в `reconstructed/.venv` Python 3.12.10: **319/319** synthetic/offscreen tests passed, без skipped. Включены 54 model/parser tests, 31 controller/window tests и проверки launch/policy/основной игры. Исправлена также тестовая resize-фикстура: геометрию проверяют у показанного offscreen-окна, чтобы Qt действительно доставлял resize events.

Независимый read-only review нашёл два P2 lifecycle-пограничных случая, скрытых первоначальным синхронным fake: асинхронный `kill()` оставлял label актуальности до `finished`, а restart из signal callback мог получить остаток старого batch или потерять новый config. Stop и close теперь немедленно помечают последний снимок non-live, Start остаётся заблокированным до выхода. Per-start `run_id` проверяется после синхронных callbacks и между stdout-порциями/строками; old config очищается до terminal signals. Семь дополнительных regression-тестов включают delayed-finish fake, same-tuple restart, reentrant failure/recovery и отмену pending launch. Реальное OS/Job timing этими fake-тестами не подтверждается.

Повторный read-only review обнаружил ещё два P2: canceled `Starting -> FailedToStart` без `finished` и `OSError` при очистке config подавляли inactive notification. Общий `_finish_run` теперь освобождает UI даже при cleanup error; own config сохраняется для безопасного retry, исключение не выводится. `FailedToStart` является отдельным terminal событием; при других runtime errors restart запрещён, пока не доставлен ожидаемый `finished`. Ещё четыре теста покрывают эти ветви, premature restart и отказ создания TemporaryDirectory; всего добавлено 11 lifecycle/error-path regression-тестов. Live-трафик, фактическое OS timing и реальные Windows file locks не проверялись.

Из рабочего каталога `I:\reverse-skill-main\pns\reconstructed` воспроизводится только offline-проверка:

```powershell
$env:QT_QPA_PLATFORM = 'offscreen'
$env:PYTHONPATH = 'I:\reverse-skill-main\pns\reconstructed'
$env:PYTHONIOENCODING = 'utf-8'
& "I:\reverse-skill-main\pns\reconstructed\.venv\Scripts\python.exe" -B -m unittest discover -s tests -v
```

### F-004
- title: recovered hexa_sort DTO доступен в отдельном диагностическом мониторе, но live-правила не подтверждены
- severity: n/a_re
- category: reverse_algo
- status: candidate
- evidence_ids: [E-048]
- location: `core/block_stacker.py:normalize_snapshot`, `core/block_stacker_capture.py:feed_record`, `ui/block_stacker_window.py`
- impact: полные очищенные DTO можно исследовать без фальшивого solver, prediction и изменения принятых мини-игр
- confidence: high
- residual_risk: confidence относится к source/offscreen поведению; live-контракт пока не проверен
- remediation: получить отдельно подтверждённый live DTO, проверить top/bottom, merge/burn/scoring, затем реализовать solver

### P-002
- title: путь отдельного диагностического DTO Block Stacker
- path_type: callflow
- start: подтверждённый оператором один входящий game-owned TCP tuple
- goal: immutable allowlisted snapshot, 35-cell view и отдельный атомарный JSON
- steps:
1. action: выбор, подтверждение и повторная проверка одного tuple/адаптера; evidence: E-048; finding: F-004
2. action: собственный Job host и bounded TCP/JSON framing; evidence: E-048; finding: F-004
3. action: полная шестипольная валидация, синхронная визуализация и атомарное сохранение; evidence: E-048; finding: F-004
- residual_risks: реальное получение DTO, порядок верха слоёв и игровая логика не проверены; первоначальный malformed prefix может ждать более ранние TCP-байты или reset

```mermaid
flowchart LR
    select["Выбор PC/LDPlayer и адаптера"] --> consent{"Подтверждение"}
    consent -- Нет --> idle["Нет capture"]
    consent -- Да --> recheck{"Tuple и адаптер неизменны"}
    recheck -- Нет --> idle
    recheck -- Да --> host["Собственный Job host"]
    host --> exact["Один входящий TCP tuple:8013"]
    exact --> frame["Bounded TCP/JSON parser"]
    frame --> dto["Полный allowlisted DTO"]
    dto --> view["35 клеток; JSON-порядок слоёв"]
    dto --> save["Атомарный отдельный JSON"]
    exact -- Несовпадение --> stop["Stop собственного дерева"]
    frame -- Блокировка --> stop
    user_stop["Stop или закрытие"] --> stop
```

Validation artifact: [block-stacker-stage1-validation.json](work/pns-minigamer-decompile/notes/block-stacker-stage1-validation.json); source evidence: [E-048](work/pns-minigamer-decompile/evidence/E-048.md). Новые зависимости, packet transmission, screen capture, управление игрой, Git-коммит и client-global изменения не выполнялись. Исторические E-047 и более ранние checkpoint artifacts оставлены неизменными.

Оператор подтвердил запуск текущей сборки 2026-11-20: [E-049](work/pns-minigamer-decompile/evidence/E-049.md). Это runtime-подтверждение запуска приложения, но не подтверждение live capture Block Stacker, получения реального DTO или готовности solver.

Затем оператор запустил пассивный захват, и монитор сохранил первый реальный очищенный DTO: [E-050](work/pns-minigamer-decompile/evidence/E-050.md). В нём наблюдаются 2 размещённых стека, 22 уникальных `cells` из диапазона геометрии 1–35, `score=0`, 3 `waits`, 5 групп `refreshs` по 3 карты, пустой `lockScoreCells` и `lockScoreCards={1:300,2:450}`. Поле не обязано передавать все 35 ID в `cells`; насильно дополнять список нельзя. Снимок не содержит неожиданных top-level keys, holder/session/token и остаётся `layer_order="unconfirmed"`, `solver_ready=false`. Один снимок не доказывает направление стека, смысл lockScoreCards или merge/scoring.

После одного контролируемого хода [E-051](work/pns-minigamer-decompile/evidence/E-051.md) две карты ожидания одного цвета — `colour=4,count=5,id=5` и `colour=4,count=4,id=4` — исчезли, а на клетке 26 появился `id=4,colour=4,count=9`. Тем самым подтверждено сохранение количества при наблюдённом одноцветном объединении (`5+4=9`). `score` остался 0, существующие карты, множество cells, refreshs и lock maps не изменились; wire-порядок cells изменился и не должен считаться семантическим. Этот ход состоял из однослойных карт и не определяет top/bottom многослойного массива.

Пользовательский скриншот [E-052](work/pns-minigamer-decompile/evidence/E-052.md) сопоставлен с последующим DTO без сохранения самого изображения. `cardId=1,cellId=11` соответствует видимой стопке с замком 300, а `cardId=2,cellId=24` — стопке с замком 450. Поэтому значения `lockScoreCards={1:300,2:450}` подтверждены как пороги разблокировки по счёту. Игра закономерно не показывает внутренние ID и номера клеток; операторские инструкции далее должны использовать цвет и относительное положение. Также подтверждено визуальное соответствие цветов: 1 красный, 2 оранжевый, 3 жёлтый, 4 зелёный, 7 фиолетовый.

Следующая тройка [E-053](work/pns-minigamer-decompile/evidence/E-053.md) была заранее описана в `refreshs` как голубая, жёлтая и двухслойная `[оранжевый, красный]`. На скриншоте верх двухслойной стопки красный, поэтому порядок DTO подтверждён как **снизу вверх**, `layers[-1]` — видимый и участвующий в merge верх. Это независимо совпадает с recovered `hexa_solver` (`layers[-1]['colour']`). Модель и монитор обновлены на `layer_order="bottom_to_top"`; solver всё ещё выключен.

Файл latest был перезаписан в 20:25:45Z с тем же SHA-256 и прежними waits, хотя игровой UI уже показал следующую тройку. Это не потеря порядка parser: recovered original sniffer использовал только `tcp src port 8013`, получал начальный полный DTO, а `HexaSortSolver.simulate_move` локально удалял выбранную карту, пополнял waits из refreshs и симулировал merge. Поэтому будущему помощнику не нужен исходящий захват для заранее рассчитанного плана; он должен детерминированно вести локальное состояние от начального DTO.

Коррекция E-051: наблюдённый before/after и сохранение количества `5+4=9` остаются фактом, но утверждение, что переход соответствует ровно одному размещению или одно размещение удаляет две waits-карты, отозвано. Полный server DTO может запаздывать или объединять несколько локальных ходов; recovered `simulate_move` удаляет ровно одну выбранную waits-карту.

После нескольких следующих ходов server DTO обновился до `score=47`: [E-054](work/pns-minigamer-decompile/evidence/E-054.md). Снимок содержит 11 стеков, 11 свободных активных клеток и очередь `[пурпурный над красным, фиолетовый×3, голубой×4]`; screenshot и normalized JSON совпадают. Все открытые верхние количества ниже recovered порога 10, что с ним согласуется, но агрегированная последовательность не раскрывает формулу 47 очков. Для контролируемой проверки доступен один простой переход: фиолетовый wait×3 рядом с дальней правой фиолетовой стопкой×7 должен дать ровно 10 и burn; нужен score сразу после этого единственного хода.

Source-only placement simulator [E-055](work/pns-minigamer-decompile/evidence/E-055.md) реализует только доказанный поднабор: одну уникальную waits-карту, refill, `layers[-1]`, recovered single-neighbour transfer и один whole-layer burn при `count>=10`. После независимого review исправлены четыре P2: неизвестный score больше не становится точным в следующем ходе; duplicate wait IDs отклоняются; BCC-only cascade/multi-burn schedule не выдаётся за точный; пустые и нулевые механические слои считаются неподдержанными. **334/334** offline tests passed. Multi-neighbour BCC, score/combo, post-burn cascade и полный search намеренно возвращают unsupported; `implemented=false`, solver UI не активирован.

Оператор выполнил предложенный ход `фиолетовый 3+7`, однако latest server DTO остался на `score=47`, а вопрос о видимом post-move счёте был закрыт без значения. Поэтому live burn и score delta этим ходом пока не подтверждены.
