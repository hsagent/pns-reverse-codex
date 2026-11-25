# Tetromino Master LDPlayer listener diagnostic fix

Дата: 2026-11-14. Matching Master remains unchanged.

## Diagnosis

- Real local discovery finds one exact PC `game.exe:8013` flow and one exact LDPlayer `Ld9BoxHeadless.exe:8013` flow.
- Both use the physical host IPv4 address, so LDPlayer NAT traffic is captured on Ethernet 3. Ethernet 4 is reserved for bridged/host-only traffic.
- The managed capture host and Win32 Job setup start successfully.
- A bounded 5-second diagnostic received zero packets; a later 10-second diagnostic received only two packets without Tetromino state. This proves startup/interface correctness but not a game event.

## Fixes

- UI source selector supports explicit PC or LDPlayer; Auto refuses ambiguity.
- Selecting LDPlayer defaults to Ethernet 3.
- Separate counters show captured packets and parsed game events.
- `packets > 0 / events = 0` instructs the user to press game Refresh or re-enter the level.
- Continuous listener starts before level entry and waits instead of expiring after 15 seconds.
- TCP parser now accepts a bounded binary prefix containing punctuation before the first complete JSON root, matching recovered behavior.
- Prefix remains capped at 4096 bytes; object/flow/aggregate bounds and fail-closed behavior remain intact.

Validation: `121/121` offline tests passed. Synthetic capture uses fake QProcess and payloads; real diagnostics were bounded, passive, exact-tuple, no-PCAP, sanitised-only runs.
