import unittest

from pns_minigamer.core.access import OwnerAccessPolicy
from pns_minigamer.core.registry import default_registry


class OwnerAccessPolicyTests(unittest.TestCase):
    def test_owner_policy_grants_registered_games_without_instance_limit(self) -> None:
        registry = default_registry()
        capabilities = OwnerAccessPolicy(registry.ids()).capabilities()
        self.assertEqual(capabilities.game_ids, frozenset(registry.ids()))
        self.assertIsNone(capabilities.instance_limit)
        self.assertTrue(capabilities.allows_feature("local_solver"))

    def test_capabilities_are_immutable(self) -> None:
        capabilities = OwnerAccessPolicy(["blockudoku"]).capabilities()
        with self.assertRaises(AttributeError):
            capabilities.instance_limit = 1


if __name__ == "__main__":
    unittest.main()
