# Matching Master readable visual assistant and passive rescan

Дата: 2026-11-13. Assistant-only ограничения сохранены.

## Readability changes

- `id` и `pos` удалены с поверхности плиток; они доступны только в tooltip и строке текущего шага.
- На плитке остаётся только крупный `configId` либо `?`.
- Подписи показываются только на доступных верхних плитках.
- Заблокированные слои полупрозрачны.
- Только текущая ручная плитка имеет зелёную рамку; весь будущий маршрут больше не окрашивает доску.
- Выполненные пользователем шаги приглушаются.
- Увеличен шаг координат, чтобы уменьшить визуальное наложение.

## GUI passive rescan

Кнопка «Сниффер: получить новые данные (15 сек)» запускает TShark через QProcess:

- один фиксированный Npcap interface;
- BPF `tcp src port 8013`;
- 15 секунд / 500 пакетов;
- promiscuous off;
- TLS/QUIC dissection и name resolution off;
- raw PCAP не создаётся;
- `SSLKEYLOGFILE` и пользовательский Wireshark profile не наследуются;
- сохраняются только sanitised `cards`, затем blocker graph атомарно обновляет локальный snapshot.

Capture не запускается при открытии окна. Пользователь явно нажимает Start/Stop. Код не управляет основной игрой и не отправляет пакеты.

Validation: `63/63` tests passed, включая offscreen GUI navigation и подтверждение, что capture controller не стартует автоматически.
