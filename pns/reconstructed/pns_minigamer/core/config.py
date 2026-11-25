from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any, Mapping


LANGUAGES = frozenset({"ru", "en", "ko"})
DATA_SOURCES = frozenset({"manual", "json"})
MAIN_GAMES = frozenset({"puzzles_survival", "puzzles_conquest", "ant_legion"})


@dataclass(frozen=True, slots=True)
class AppConfig:
    schema_version: int = 1
    language: str = "ru"
    selected_game: str = "blockudoku"
    main_game: str = "puzzles_survival"
    data_source: str = "manual"
    capture_enabled: bool = False
    sync_enabled: bool = False
    updates_enabled: bool = False

    def __post_init__(self) -> None:
        if self.schema_version != 1:
            raise ValueError("Unsupported configuration schema")
        if self.language not in LANGUAGES:
            raise ValueError(f"Unsupported language: {self.language}")
        if self.main_game not in MAIN_GAMES:
            raise ValueError(f"Unsupported main game: {self.main_game}")
        if self.data_source not in DATA_SOURCES:
            raise ValueError(f"Unsupported data source: {self.data_source}")
        if not self.selected_game:
            raise ValueError("selected_game cannot be empty")
        if self.capture_enabled or self.sync_enabled or self.updates_enabled:
            raise ValueError("M1 owner/offline mode keeps network services disabled")

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, value: Mapping[str, Any]) -> "AppConfig":
        allowed = {field for field in cls.__dataclass_fields__}
        unknown = set(value) - allowed
        if unknown:
            raise ValueError(f"Unknown configuration fields: {sorted(unknown)}")
        return cls(**dict(value))
