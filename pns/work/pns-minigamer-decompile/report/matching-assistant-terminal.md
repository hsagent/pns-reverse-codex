# Matching Master terminal assistant search

Дата: 2026-11-13. Эта запись supersedes E-009 и не изменяет immutable прошлое Evidence.

## Corrected objective

Planner больше не останавливается на первом раскрытом unknown tile. Он продолжает перебирать безопасные известные плитки, учитывая:

- blocker graph;
- buffer capacity `7`;
- автоматическое удаление трёх одинаковых `configId`;
- запрет выбора `configId=0` до нового снимка;
- transposition states и bounded search limits.

Возвращается самый длинный найденный terminal path: после его выполнения известных допустимых ходов нет. Далее нужен новый sanitised capture, поскольку раскрытые неизвестные получают новые `configId`.

## Current result

- Manual moves: `62`.
- Final buffer length: `6`, ниже лимита 7.
- Revealed unknown IDs: `17, 87, 97, 103, 163`.
- Terminal next action: `recapture`.
- Visited states: около `57k`.
- Search limit: `timeout`; `search_complete=false`.

Следовательно, путь безопасен и терминален для найденной ветки, но не заявляется глобально максимальным среди всего пространства.

GUI показывает один шаг за раз через кнопки «Назад»/«Следующая». Каждый шаг содержит tile ID, configId, `(x,y)` и `pos`. Управление игрой, автоматические клики, injection и отправка пакетов отсутствуют.

Validation: `63/63` tests passed, включая terminal-branch objective и manual step navigation.
