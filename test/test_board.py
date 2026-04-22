import textwrap
import unittest

from src.board import SudokuBoard, SudokuData
from src.exception import ForbiddenItemSettingError, InputDimensionError, InputSizeError

def get_sudoku_data() -> SudokuData:
    return [
        [1, 2, 3, 4], 
        [1, 2, 3, 4], 
        [1, 2, 3, 4], 
        [1, 2, 3, 4]
    ]

def get_sudoku_data_repr() -> str:
    return textwrap.dedent(
        """
        +-----+-----+
        | 1 2 | 3 4 |
        | 1 2 | 3 4 |
        +-----+-----+
        | 1 2 | 3 4 |
        | 1 2 | 3 4 |
        +-----+-----+
        """
    ).strip('\n')

class TestSudokuBoard(unittest.TestCase):
    def setUpClass(self):
        self._sudoku_data = get_sudoku_data()
        self._sudoku_data_repr = get_sudoku_data_repr()
        self.board = SudokuBoard(self._sudoku_data)

    def test_copy(self):
        self.assertEqual(self.board, self.board.copy())

    def test_flatten(self):
        self.assertEqual(
            self.board.flatten(),
            [1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4]
        )

    def test_data(self):
        self.assertEqual(self.board.data, self._sudoku_data)

    def test_size(self):
        self.assertEqual(self.board.size, 4)

    def test_validate_input_dimension(self):
        with self.assertRaises(InputDimensionError):
            SudokuBoard([[1], [1, 2]])
    
    def test_validate_input_size(self):
        with self.assertRaises(InputSizeError):
            SudokuBoard([[1, 2, 3], [1, 2, 3], [1, 2, 3]])

    def test__getitem(self):
        with self.subTest('Get cell'):
            self.assertEqual(self.board[0, 0], 1)

        with self.subTest('Get row'):
            self.assertEqual(self.board[0], [1, 2, 3, 4])
            self.assertEqual(self.board[0, :], [1, 2, 3, 4])

        with self.subTest('Get row slice'):
            self.assertEqual(self.board[0, 0:2], [1, 2])

        with self.subTest('Get col'):
            self.assertEqual(self.board[:, 0], [1, 1, 1, 1])

        with self.subTest('Get col slice'):
            self.assertEqual(self.board[0:2, 0], [1, 1])

        with self.subTest('Get square slice'):
            self.assertEqual(self.board[1:3, 1:3] == [[2, 3], [2, 3]])

    def test__len(self):
        self.assertEqual(len(self.board), 4)

    def test__setitem(self):
        tmp_board = self.board.copy()

        with self.subTest('Set cell value'):
            tmp_board[0, 0] = 5
            self.assertEqual(tmp_board[0, 0], 5)

        with self.subTest('Fail set cell value type'):
            with self.assertRaises(ForbiddenItemSettingError):
                tmp_board[0, 0] == [0]

        with self.subTest('Fail set cell value range'):
            with self.assertRaises(ForbiddenItemSettingError):
                tmp_board[0:2, 0] == 0

    def test__repr(self):
        self.assertEqual(repr(self.board), self._sudoku_data_repr)
        