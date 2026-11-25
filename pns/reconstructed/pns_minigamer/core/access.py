from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


OWNER_FEATURES = frozenset(
    {
        "manual_input",
        "json_input",
        "local_solver",
        "settings",
        "history",
    }
)


@dataclass(frozen=True, slots=True)
class AccessCapabilities:
    game_ids: frozenset[str]
    features: frozenset[str]
    instance_limit: int | None = None

    def allows_game(self, game_id: str) -> bool:
        return game_id in self.game_ids

    def allows_feature(self, feature: str) -> bool:
        return feature in self.features


class OwnerAccessPolicy:
    """Local rightsholder policy with no account, network, or hardware checks."""

    def __init__(
        self,
        game_ids: Iterable[str],
        features: Iterable[str] = OWNER_FEATURES,
    ) -> None:
        normalized_games = frozenset(str(game_id).strip() for game_id in game_ids)
        normalized_features = frozenset(str(feature).strip() for feature in features)
        if "" in normalized_games or "" in normalized_features:
            raise ValueError("Capability identifiers cannot be empty")
        self._capabilities = AccessCapabilities(
            game_ids=normalized_games,
            features=normalized_features,
            instance_limit=None,
        )

    def capabilities(self) -> AccessCapabilities:
        return self._capabilities
