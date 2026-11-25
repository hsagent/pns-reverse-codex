"""Source-only разбор полных снимков Block Stacker поверх существующего TCP-фреймера."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from .block_stacker import BlockStackerSnapshot, SnapshotValidationError, _snapshot_candidates, normalize_snapshot
from .blockudoku_capture import BlockudokuJsonAssembler, _JsonFrame
from .traffic_json import TcpPayloadRecord


class BlockStackerJsonAssembler(BlockudokuJsonAssembler):
    """Использует только TCP-фреймер родителя, без Tetromino-событий и истории поля."""

    ERROR_FIELDS = ("fields", "cards", "cells", "score", "waits", "refreshs", "lock_cells", "lock_cards")

    def _new_frame(self) -> _JsonFrame:
        return _JsonFrame(validate_root_start=True)

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self._rejected_envelopes = 0
        self._invalid_snapshots = 0
        self._snapshot_errors = dict.fromkeys(self.ERROR_FIELDS, 0)

    def reset(self) -> None:
        super().reset()
        self._rejected_envelopes = 0
        self._invalid_snapshots = 0
        self._snapshot_errors = dict.fromkeys(self.ERROR_FIELDS, 0)

    @staticmethod
    def _is_game_envelope(value: Any) -> bool:
        """Для resync распознаёт только шесть ключей в разрешённых контейнерах hexa_sort."""
        if not isinstance(value, (Mapping, list)):
            return False
        root = {"result": value} if isinstance(value, list) else value
        try:
            return bool(_snapshot_candidates(root))
        except (ValueError, TypeError, UnicodeError, RecursionError):
            return False

    @property
    def statistics(self) -> dict[str, int]:
        """Расширяет безопасные счётчики родителя; его reset сбрасывает и эти значения."""
        return {
            **super().statistics,
            "stacker_snapshots": self._full_states,
            "rejected_snapshots": self._rejected_states,
            "rejected_envelopes": self._rejected_envelopes,
            "invalid_snapshots": self._invalid_snapshots,
            **{f"invalid_{key}": count for key, count in self._snapshot_errors.items()},
            "incomplete_frames": sum(flow.scanner.start is not None for flow in self._flows.values()),
            "json_depth": max((len(flow.scanner.closers) for flow in self._flows.values()), default=0),
            "json_string": int(any(flow.scanner.quoted for flow in self._flows.values())),
        }

    def feed_record(self, record: TcpPayloadRecord) -> tuple[BlockStackerSnapshot, ...]:
        """Возвращает все новые полные серверные снимки в порядке JSON/TCP, без дельт."""
        if record.flow.source_port != 8013:
            return ()
        snapshots: list[BlockStackerSnapshot] = []
        for envelope in self._feed_envelopes(record):
            try:
                candidates = _snapshot_candidates(envelope)
            except (ValueError, TypeError, UnicodeError, RecursionError):
                self._rejected_states += 1
                self._rejected_envelopes += 1
                continue
            for candidate in candidates:
                try:
                    snapshot = normalize_snapshot(candidate)
                except (ValueError, TypeError, UnicodeError, RecursionError) as exc:
                    self._rejected_states += 1
                    self._invalid_snapshots += 1
                    if isinstance(exc, SnapshotValidationError) and exc.field in self._snapshot_errors:
                        self._snapshot_errors[exc.field] += 1
                    continue
                snapshots.append(snapshot)
        self._full_states += len(snapshots)
        self._game_events += len(snapshots)
        return tuple(snapshots)

    def add_record(self, record: TcpPayloadRecord) -> BlockStackerSnapshot | None:
        """Возвращает последний новый снимок либо None, не повторяя ранее выданный."""
        snapshots = self.feed_record(record)
        return snapshots[-1] if snapshots else None
