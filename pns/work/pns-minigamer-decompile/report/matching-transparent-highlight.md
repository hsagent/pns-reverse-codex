# Matching Master transparent current-step highlight

Дата: 2026-11-14.

Предыдущий current-step renderer поднимал background rectangle поверх PNG и мог закрывать изображение плитки. Background и hint теперь разделены:

- PNG остаётся на своём graphics layer с opacity `1.0`;
- отдельный `QGraphicsRectItem` расположен выше изображения;
- overlay использует `NoBrush` и зелёный pen шириной 5 px;
- заливка отсутствует, содержимое плитки полностью видно;
- completed/blocked opacity продолжает применяться к изображению отдельно.

Validation: `68/68` tests passed; regression test проверяет visible highlight и неизменную image opacity.
