# Owner/offline source milestone M2

Дата: 2026-11-13. Основание: пользователь подтвердил статус правообладателя.

Исходный проект: `../../reconstructed`. Оригинальный EXE и recovered PyArmor/BCC-файлы не изменялись и не исполнялись.

## Реализованные игры

| Registry ID | Режим | Проверенный контракт |
|---|---|---|
| `blockudoku` | offline exact-search | поле 9x9, фигуры, линии/колонки/3x3, replay |
| `flask` | offline DFS | Water Sort, top-color runs, capacity, cycle detection |
| `sniffer_3_image` | explicit-blockers offline DFS | buffer 7, triples, blockers, transposition |
| `match3` | classic offline | swaps, matches, bonuses, cascades, gravity; no refill/boosters |
| `solitaire` | offline DFS | adjacency, deck fallback, blocker heuristic |

Каждый модуль имеет JSON CLI, PySide6 owner/offline окно и stdlib unit tests. Remote auth, subscription, HWID, sync, updater, Npcap и старая база отсутствуют.

## Проверка

- `38/38` unittest passed, включая Qt offscreen MainWindow.
- Blockudoku, Solitaire, Match-3, Water Sort и Matching Master JSON CLI прошли на фиксированных примерах.
- GUI M2 запущен отслеживаемым непостоянным процессом.
- `shiboken6==6.12.0` и `PySide6-Essentials==6.12.0` установлены только в `reconstructed/.venv` из wheel с проверенными SHA-256, зафиксированными в основном отчёте.

## Не включены как готовые

| Registry ID | Блокер |
|---|---|
| `hexa_sort` | solver зависит от Card Master merge/scoring semantics; восстановленный CDC неполон |
| `slidris` | `GameState.apply_move/get_possible_moves/queue` и search core BCC-native |
| `tidy_master` | controller и task logic BCC-native |
| `card_duel` | power calculation и controller BCC-native; standalone solver отсутствует |

Эти четыре пункта остаются `implemented=false`. UI показывает их как ожидающие реконструкции; фиктивные результаты не выдаются.

## Evidence chain

- E-006: M1 owner/offline source, Qt provenance и 21 проверки.
- E-007: M2 source milestone, пять реализованных игр и 38 проверок.
- Старые E-001/E-003 сохраняются неизменными, но их binary artifacts были удалены Kaspersky; они не требуются для запуска нового source-проекта.
