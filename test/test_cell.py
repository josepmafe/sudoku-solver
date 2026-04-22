import unittest

from src.cell import EmptyCell

class TestEmptyCell(unittest.TestCase):
    def setUpClass(self):
        self.empty_cell = EmptyCell()

    def test_singleton(self):
        self.assertIs(self.empty_cell, EmptyCell())

    def test_value(self):
        self.assertEqual(self.empty_cell._VALUE, EmptyCell._VALUE)