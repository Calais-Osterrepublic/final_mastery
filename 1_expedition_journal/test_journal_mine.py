# Imports testing tools and the program tested
import unittest
import journal

# every test method resides in one Test class derivative
class TestJournalMine(unittest.TestCase):
    # Test 1: 
    def test_place_with_a_space(self):
        # makes test_space.txt file
        path = "test_space.txt"
        
        # removes existing text, should any exist
        with open(path, "w") as file:
            file.write("")
        
        # adds Glow Worm Grotto with gold value 12 into the test_space.txt file
        # using journal.add_entry
        journal.add_entry(path, "Glow Worm Grotto", 12)

        # checks if Glow Worm Grotto shows up with gold value 12
        # when journal.read_entries
        # shows both values if the assert fails
        self.assertEqual(journal.read_entries(path), [("Glow Worm Grotto", 12)])

    # Test 2:
    def test_total_after_three_entries(self):
        # makes test_total.txt file for testing
        path = "test_total.txt"

        # removes existing text, should any exist
        with open(path, "w") as file:
            file.write("")

        
        journal.add_entry(path, "Mushroom Hall", 15)
        journal.add_entry(path, "Echo Chamber", 5)
        journal.add_entry(path, "Crystal Gallery", 40)

        # SKILL 1.5
        self.assertEqual(journal.total_gold(path), 60)

        
        
if __name__ == "__main__":
    unittest.main()