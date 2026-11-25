from __future__ import annotations

from dataclasses import dataclass
from typing import Iterator


@dataclass(frozen=True, slots=True)
class GameDescriptor:
    game_id: str
    name: str
    implemented: bool
    data_sources: tuple[str, ...]
    compatible_titles: tuple[str, ...]
    monitor_available: bool = False

    @property
    def launchable(self) -> bool:
        """Выход: доступно ли реальное окно; готовность solver остаётся отдельным признаком."""
        return self.implemented or self.monitor_available

    def to_dict(self) -> dict[str, object]:
        return {
            "game_id": self.game_id,
            "name": self.name,
            "implemented": self.implemented,
            "monitor_available": self.monitor_available,
            "data_sources": list(self.data_sources),
            "compatible_titles": list(self.compatible_titles),
        }


class GameRegistry:
    def __init__(self, games: tuple[GameDescriptor, ...]) -> None:
        by_id = {game.game_id: game for game in games}
        if len(by_id) != len(games):
            raise ValueError("Duplicate game identifiers")
        self._games = games
        self._by_id = by_id

    def __iter__(self) -> Iterator[GameDescriptor]:
        return iter(self._games)

    def ids(self) -> tuple[str, ...]:
        return tuple(game.game_id for game in self._games)

    def get(self, game_id: str) -> GameDescriptor:
        try:
            return self._by_id[game_id]
        except KeyError as exc:
            raise KeyError(f"Unknown game: {game_id}") from exc


def default_registry() -> GameRegistry:
    offline_sources = ("manual", "json")
    titles = ("puzzles_survival", "puzzles_conquest", "ant_legion")
    return GameRegistry(
        (
            GameDescriptor("blockudoku", "Tetromino Master / Мастер Тетромино", True, offline_sources, titles),
            GameDescriptor("hexa_sort", "Block Stacker / Укладчик блоков", False,
                           ("traffic",), ("puzzles_survival",), monitor_available=True),
            GameDescriptor("slidris", "Slidris / Gem Master", False, offline_sources, titles),
            GameDescriptor("flask", "Water Sort", True, offline_sources, titles),
            GameDescriptor("sniffer_3_image", "3 Image / Matching Master", True, offline_sources, titles),
            GameDescriptor("tidy_master", "Tidy Master", False, offline_sources, ("puzzles_survival", "puzzles_conquest")),
            GameDescriptor("card_duel", "Card Duel", False, offline_sources, ("puzzles_survival", "puzzles_conquest")),
            GameDescriptor("match3", "Match-3 (classic)", True, offline_sources, titles),
            GameDescriptor("solitaire", "Solitaire", True, offline_sources, titles),
        )
    )
