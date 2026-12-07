import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from player import Player
from query_builder import QueryBuilder
from query_parser import parse
from statistics import Statistics


class InMemoryReader:
    def __init__(self, players):
        self._players = players

    def get_players(self):
        return self._players


class QueryParserTeamTests(unittest.TestCase):
    def test_team_query_matches_team(self):
        matcher = parse("team = NYR")
        self.assertTrue(matcher.test(Player("A", "NYR", 5, 3)))
        self.assertFalse(matcher.test(Player("B", "EDM", 5, 3)))


class QueryParserNumericTests(unittest.TestCase):
    def setUp(self):
        self.player = Player("A", "NYR", 10, 20)

    def test_goals_defaults_to_goals_attribute(self):
        matcher = parse("goals >= 10")
        self.assertTrue(matcher.test(self.player))

    def test_numeric_operators(self):
        cases = {
            "goals = 10": True,
            "goals > 9": True,
            "goals >= 10": True,
            "goals < 11": True,
            "goals <= 10": True,
            "goals > 10": False,
            "goals <= 9": False,
        }

        for query, expected in cases.items():
            with self.subTest(query=query):
                self.assertEqual(parse(query).test(self.player), expected)

    def test_assists_and_points_are_supported(self):
        self.assertTrue(parse("assists >= 20").test(self.player))
        self.assertTrue(parse("points = 30").test(self.player))


class QueryParserBooleanTests(unittest.TestCase):
    def setUp(self):
        self.nyr = Player("NYR Player", "NYR", 12, 20)
        self.edm = Player("EDM Player", "EDM", 55, 5)

    def test_and_query(self):
        query = parse("team = NYR and goals >= 10 and goals < 20")
        equivalent = (
            QueryBuilder()
            .plays_in("NYR")
            .has_at_least(10)
            .has_fewer_than(20)
        )

        self.assertTrue(query.test(self.nyr))
        self.assertFalse(query.test(self.edm))
        self.assertTrue(equivalent.build().test(self.nyr))

    def test_or_query(self):
        matcher = parse("team = NYR or team = EDM")
        self.assertTrue(matcher.test(self.nyr))
        self.assertTrue(matcher.test(self.edm))

    def test_and_precedes_or(self):
        matcher = parse("team = NYR and goals >= 10 or team = EDM and goals >= 50")
        self.assertTrue(matcher.test(self.nyr))
        self.assertTrue(matcher.test(self.edm))
        self.assertFalse(matcher.test(Player("Low", "EDM", 49, 1)))


class QueryParserValidationTests(unittest.TestCase):
    def test_empty_query_is_rejected(self):
        with self.assertRaises(ValueError):
            parse("   ")

    def test_unknown_attribute_is_rejected(self):
        with self.assertRaises(ValueError):
            parse("name = A")

    def test_unknown_operator_is_rejected_for_numeric_attribute(self):
        with self.assertRaises(ValueError):
            parse("goals != 10")

    def test_non_integer_value_is_rejected(self):
        with self.assertRaises(ValueError):
            parse("goals >= many")


class QueryParserStatisticsTests(unittest.TestCase):
    def test_statistics_uses_built_matcher(self):
        players = [
            Player("One", "NYR", 12, 20),
            Player("Two", "NYR", 5, 20),
            Player("Three", "EDM", 15, 20),
        ]
        statistics = Statistics(InMemoryReader(players))

        matches = statistics.matches(parse("team = NYR and goals >= 10"))

        self.assertEqual([player.name for player in matches], ["One"])


class QueryParserPublicAPITests(unittest.TestCase):
    def test_parse_returns_matcher(self):
        matcher = parse("team = NYR")
        self.assertTrue(hasattr(matcher, "test"))


if __name__ == "__main__":
    unittest.main()
