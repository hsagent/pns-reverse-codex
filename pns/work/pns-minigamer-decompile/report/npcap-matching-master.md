# Matching Master passive capture validation

Дата: 2026-11-13. Основание: правообладатель явно разрешил узкий пассивный capture собственного игрового процесса.

## Scope

- TShark `4.6.9`, Npcap `1.83`.
- Один физический интерфейс Intel Ethernet, promiscuous mode отключён.
- Один подтверждённый TCP flow игрового `game.exe`, серверный порт `8013`.
- Лимит каждого запуска: 10–15 секунд, максимум 500 пакетов.
- TLS/QUIC dissection и name resolution отключены.
- Raw PCAP, TLS keys, cookies, tokens, полный payload и endpoint addresses не сохранялись.
- Live payload существовал только в памяти TShark и sanitising parser.

## Результат

Recovered protocol contract подтверждён:

- транспорт содержит plaintext JSON;
- обнаружены маркеры `content` и `cards`;
- TCP JSON может начинаться после capture gap, поэтому assembler исправлен для обработки нескольких непрерывных chunks;
- итоговый снимок содержит `180` cards;
- allowlisted schema: `id`, `configId`, `type`, `x`, `y`, `pos`;
- `179` field tiles (`type=1`) и `1` buffer tile (`type=3`);
- `134` field tiles имеют известный `configId`, `45` покрытых tiles имеют `configId=0`;
- адреса, auth/session-поля и остальные ключи отброшены до сохранения.

Sanitised local artifacts, исключённые из Git:

```text
reconstructed/captures/matching_master_latest.json
reconstructed/captures/matching_master_diagnostics.json
reconstructed/captures/matching_master_puzzle.json
```

## Blocker graph

Blocker rule восстановлен непосредственно из `numba_solver_core.pyc.1shot.das`:

```text
other.pos < tile.pos and abs(other.x - tile.x) <= 1 and abs(other.y - tile.y) <= 1
```

Из sanitised cards построен явный blocker graph и отделён buffer. Текущий summary:

```json
{
  "total_cards": 180,
  "field_tiles": 179,
  "buffer_tiles": 1,
  "known_tiles": 134,
  "unknown_tiles": 45,
  "solver_ready": false,
  "requires_recapture": true
}
```

Полное решение сейчас не выдаётся: неизвестные покрытые tiles должны раскрыться после легальных ходов и следующего sanitised snapshot. Это не ошибка capture.

## Реализация и проверка

- `core/capture.py`: allowlisted interface/filter plan и metadata codec.
- `core/traffic_json.py`: bounded TCP multi-chunk reassembly, JSON extraction и diagnostics.
- `capture_matching_master.py`: stdin sanitiser, сохраняющий только cards schema.
- `core/matching_capture.py`: field/buffer split и blocker graph.
- `prepare_matching_capture.py`: derived solver snapshot.
- Matching Master GUI умеет загрузить последний snapshot и показывает readiness.
- Полный source suite: `57/57` tests passed.

Повторный capture не должен автоматически расширять interface/port/filter и не должен сохранять raw PCAP.
