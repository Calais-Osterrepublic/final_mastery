# Imports testing tools and the program tested
import os
import tempfile
import unittest

import roster


class TestRosterMine(unittest.TestCase):
    # Taken from test_roster
    def setUp(self):
        folder = tempfile.mkdtemp()
        self.db = os.path.join(folder, "test_guild.db")
        roster.create_table(self.db)

    # Test 1 
    # SKILL 2.7 - Unit tests: write a test class that extends unittest.TestCase 
    # and use assertEqual on a query result.
    def test_heroes_in_role_returns_two_heros_of_role(self):
        # Arrange
        # Creates two heros
        roster.add_hero(self.db, "Kaiserin", "Mage", 5)
        roster.add_hero(self.db, "Gracchus", "Mage", 9)

        # Act
        result = roster.heroes_in_role(self.db, "Mage")

        # Assert
        self.assertEqual(result, [("Gracchus", 9), ("Kaiserin", 5)])

    # Test 2
    def test_heroes_average_level_returns_average(self):
        # Arrange
        # Creates two heros
        roster.add_hero(self.db, "Tarquatus", "Janitor", 6)
        roster.add_hero(self.db, "Marcellus", "Warrior", 8)

        # Act
        result = roster.average_level(self.db)

        # Assert
        self.assertEqual(result, 7)