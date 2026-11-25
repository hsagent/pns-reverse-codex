# Matching Master screenshot tile crop editor

Дата: 2026-11-13. Редактор работает локально и не меняет assistant-only ограничения.

## Workflow

1. Matching Master → «Нарезать иконки 1–16».
2. Открыть PNG/JPG/BMP/WebP screenshot.
3. Выбрать `configId` от 1 до 16.
4. Выделить одну плитку мышью и проверить preview.
5. Нажать «Сохранить выделение»; ID автоматически переключается на следующий.

Создаются только:

```text
reconstructed/assets/matching_master/tiles/01.png
...
reconstructed/assets/matching_master/tiles/16.png
```

Исходный screenshot не копируется и не изменяется. PNG записывается через temporary file и atomic replacement.

## Board rendering

- При наличии PNG numeric fallback заменяется изображением на field и buffer.
- Unknown `configId=0` остаётся `?`.
- Current manual move использует зелёную рамку поверх иконки.
- Blocked и completed tiles изменяют opacity изображения.
- Иконки обновляются сразу после сохранения/закрытия редактора.
- При отсутствии отдельного PNG остаётся стабильная цветная плитка с номером.

Validation: `68/68` tests passed, включая exact crop rectangle, PNG save, icon load and offscreen board rendering.
