import unittest

from src.board import SudokuBoard, SudokuData
from src.exception import InputValueError
from src.validator import SudokuValidator

def get_valid_sudoku_board() -> SudokuBoard:
    sudoku_data = [
        [1, 2, 3, 4], 
        [3, 4, 1, 2], 
        [2, 3, 4, 1], 
        [4, 1, 2, 0]
    ]
    return SudokuBoard(sudoku_data, validate=False)

def get_invalid_sudoku_board() -> SudokuBoard:
    sudoku_data = [
        [1, 2, 3, 4], 
        [3, 4, 1, 2], 
        [2, 3, 4, 1], 
        [4, 1, 2, 4]
    ]
    return SudokuBoard(sudoku_data, validate=False)

def get_invalid_sudoku_data() -> SudokuData:
    return [
        [1, 2, 3, 5], 
        [3, 4, 1, 2], 
        [2, 3, 4, 1], 
        [4, 1, 2, 3]
    ]

class TestSudokuValidator(unittest.TestCase):

    def setUpClass(self):
        self._validator_valid = SudokuValidator(get_valid_sudoku_board())
        self._validator_invalid = SudokuValidator(get_invalid_sudoku_board())
    
    def test_validate_input_values(self):
        with self.assertRaises(InputValueError):
            SudokuValidator(get_invalid_sudoku_data())
            
    def test_is_index_valid(self):
        ...

    def test_is_row_valid(self):
        with self.subTest('Valid row'):
            self.assertTrue(self._validator_valid._is_row_valid(3))

        with self.subTest('Invalid row'):
            self.assertFalse(self._validator_invalid._is_row_valid(3))

    def test_is_col_valid(self):
        with self.subTest('Valid col'):
            self.assertTrue(self._validator_valid._is_col_valid(3))

        with self.subTest('Invalid col'):
            self.assertFalse(self._validator_invalid._is_col_valid(3))

    def test_find_block(self):
        self.assertEqual(
            self._validator_valid._find_block(3, 3),
            SudokuBoard([[4, 1], [2, 0]])
        )

    def test_is_block_valid(self):
        with self.subTest('Valid block'):
            self.assertTrue(self._validator_valid._is_block_valid(3, 3))

        with self.subTest('Invalid block'):
            self.assertFalse(self._validator_invalid._is_block_valid(3, 3))

    def test_is_valid(self) -> bool:
        with self.subTest('Valid board status'):
            self.assertTrue(self._validator_valid.is_valid())

        with self.subTest('Invalid board status'):
            self.assertFalse(self._validator_invalid.is_valid())
    
    def test_is_value_in_index_valid(self):
        ...

    def test_is_value_in_row_valid(self):
        with self.subTest('Valid value in row'):
            self.assertTrue(self._validator_valid._is_value_in_row_valid(3, 3))

        with self.subTest('Invalid value in row'):
            self.assertTrue(self._validator_valid._is_value_in_row_valid(3, 4))

    def test_is_value_in_col_valid(self):
        with self.subTest('Valid value in col'):
            self.assertTrue(self._validator_valid._is_value_in_col_valid(3, 3))

        with self.subTest('Invalid value in col'):
            self.assertTrue(self._validator_valid._is_value_in_col_valid(3, 4))

    def test_is_value_in_block_valid(self):
        with self.subTest('Valid value in block'):
            self.assertTrue(self._validator_valid._is_value_in_block_valid(3, 3, 3))

        with self.subTest('Invalid value in block'):
            self.assertTrue(self._validator_valid._is_value_in_block_valid(3, 3, 4))

    def test_is_value_in_cell_valid(self):
        with self.subTest('Valid value in block'):
            self.assertTrue(self._validator_valid.is_value_in_cell_valid(3, 3, 3))

        with self.subTest('Invalid value in block'):
            self.assertTrue(self._validator_valid.is_value_in_cell_valid(3, 3, 4))
