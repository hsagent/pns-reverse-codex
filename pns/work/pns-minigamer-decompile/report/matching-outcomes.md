# Matching Master solver outcomes

Дата: 2026-11-13. Assistant-only ограничения не изменены.

## Outcomes

| Outcome | GUI message |
|---|---|
| `full_solution` | Полное решение найдено: все плитки можно снять. |
| `recapture_required` | Известные ходы исчерпаны; выполните маршрут и запустите новый sniff. |
| `search_incomplete` | Поиск ограничен лимитом; отсутствие полного решения не доказано. |
| `no_solution` | Решение не найдено: нет допустимого варианта снять все плитки. |

`no_solution` нельзя выводить по timeout/node limit. Он появляется только для завершённой terminal branch, где полный сбор невозможен и нет доступного unknown frontier для нового снимка.

## Unknown bypass

Плитки `configId=0` никогда не выбираются. Planner оставляет их на поле и продолжает все другие доступные известные ветки. Новый sniff запрашивается только когда дальнейших известных допустимых ходов нет и раскрытые unknown должны получить `configId`.

Полностью снятое поле с непустым unmatched buffer больше не считается решением; это `no_solution`.

Validation: `64/64` tests passed, включая unknown-at-start bypass, independent known triple continuation, unmatched-final-buffer failure и GUI outcome banner.
