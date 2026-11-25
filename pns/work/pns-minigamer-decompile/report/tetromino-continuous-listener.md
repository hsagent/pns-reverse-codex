# Tetromino Master continuous passive listener

Дата: 2026-11-14. Правообладатель уточнил: recovered/internal `blockudoku` module соответствует **Tetromino Master / Мастер Тетромино**, а не Block Stacker. Matching Master milestone не изменён.

## Sources and interfaces

Пользователь явно выбирает один источник:

- `PC`: только `game.exe` из allowlisted Puzzles & Survival path;
- `LDPlayer`: только `Ld9BoxHeadless.exe`, `LdVBoxHeadless.exe`, `dnplayer.exe` или `ldplayer.exe` из allowlisted LDPlayer paths;
- `Auto`: разрешён только когда активен ровно один подходящий поток.

Выбирается один интерфейс:

- Ethernet 3 для PC и LDPlayer NAT;
- Ethernet 4 для LDPlayer VirtualBox/bridged.

Read-only discovery на реальной системе подтвердил одновременно один PC и один LDPlayer host-owned TCP flow с remote port 8013. Endpoint addresses, command lines, auth/session values и MAC не записаны в Evidence.

## Continuous capture safety

- Capture стартует только после GUI confirmation dialog.
- Каждый TShark использует один exact owned tuple и один выбранный Npcap interface.
- Reconnect supervisor раз в 2 секунды заменяет только tuple того же выбранного source.
- При неоднозначности/отсутствии потока listener ждёт; BPF не расширяется.
- Promiscuous mode, name resolution, TLS/QUIC dissection и raw PCAP отключены.
- TShark internal session reset выполняется каждые 10k пакетов; capture не завершается.
- Отдельный Python host назначает себя Win32 Job Object с `KILL_ON_JOB_CLOSE` до запуска TShark; dumpcap наследует job.
- Stop/закрытие окна убивает только owned host job tree и ожидает подтверждение завершения.
- Никакие пакеты не отправляются; игра не управляется.

## Streaming bounds and freshness

- максимум 2 MiB aggregate, 16 flows, 128 KiB per flow, 64 queued segments;
- 64 KiB per JSON frame, bounded nesting/candidate counts;
- consumed bytes удаляются сразу; последовательность свыше 2 MiB complete events не увеличивает retained buffer;
- raw TCP seq32 wrap, overlap and retransmission suppression supported;
- framing conflict/limit violation blocks only affected flow until listener reset;
- every new event emits immediately, not at process exit;
- board history is isolated per flow;
- `board_current=true` only for event with current `blockMap`;
- pieces-only update invalidates solver result and cannot silently use stale board;
- full event cancels stale worker by revision and optionally launches new async solve.

Only the latest sanitised event is atomically saved. Full payload, endpoint data and process metadata are not persisted.

Validation: `120/120` offline tests passed, including synthetic >2 MiB stream, seq32 wrap, retransmission suppression, Job-before-spawn order, fake-QProcess stop, PC/LDPlayer allowlisting, offscreen GUI and stale-result rejection paths. Live continuous capture was not started during this validation.
