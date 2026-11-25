# Tetromino Master PC and LDPlayer persistent listener

Дата: 2026-11-14. Matching Master remains frozen.

## Runtime discovery

Read-only Windows TCP owner discovery confirmed two simultaneous server-port-8013 flows:

- allowlisted Puzzles & Survival `game.exe` source;
- allowlisted LDPlayer `Ld9BoxHeadless.exe` source.

LDPlayer NAT uses the physical host IPv4 interface, therefore Ethernet 3 is the correct default. Ethernet 4 remains available only for bridged/host-only traffic. Auto mode refuses ambiguity when both sources are active.

## Persistent listener

- User explicitly selects Auto, PC or LDPlayer and one Npcap interface.
- Confirmation dialog discloses continuous capture and tuple-follow behavior.
- Listener waits until Stop/window close; it has no duration or packet cap.
- Supervisor checks the selected source every two seconds and replaces only its exact tuple after reconnect.
- Missing/ambiguous flow enters waiting state; BPF is never broadened.
- Dedicated Python capture host assigns itself to `KILL_ON_JOB_CLOSE` Job Object before spawning TShark/dumpcap.
- Stop kills the owned host; Job closure kills its capture descendants.
- TShark uses raw TCP sequence numbers and bounded dissector-state reset.
- Incremental parser emits new events immediately and discards consumed stream data.
- GUI shows separate packet and parsed-event counters.
- Pieces-only event invalidates the solver until an authoritative field is available.
- New full state cancels old revision search and may launch async auto-solve.

## Validation

- 121/121 synthetic/offscreen tests pass.
- More than 2 MiB of complete synthetic events retained zero parser buffer.
- Sequence wrap, overlaps, retransmits, gaps, framing bounds and flow isolation are tested.
- Fake-QProcess tests verify no automatic launch, idempotent Stop and Job-before-spawn ordering.
- Real bounded LDPlayer host diagnostic started successfully on Ethernet 3. A short window had no game-state event; the production listener therefore waits continuously and instructs the user to start before entering/reloading the level.
- No PCAP, raw payload, endpoint, command line, token or auth/session value is retained in this report.
