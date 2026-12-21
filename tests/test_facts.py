import unittest
from src.fun_facts.main import get_random_fact
from src.fun_facts.core.facts import fun_facts

class TestRandomFact(unittest.TestCase):

    def test_newar_fact(self):
        actual = get_random_fact("newar")
        self.assertIn(actual, fun_facts["newar"])

    def test_any_fact(self):
        actual = get_random_fact("random")
        self.assertTrue(
        any(actual in facts for facts in fun_facts.values())
    )