import unittest
from typing import Type

from src.board import SudokuBoard, SudokuData
from src.solver import SudokuSolver, SudokuSolverV1, SudokuSolverV2, SudokuSolverV3

def get_small_sudoku_data() -> SudokuData:
    return [
        [1, 2, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 0],
        [0, 3, 0, 0],
    ]

def get_small_sudoku_solved_board() -> SudokuBoard:
    solved_data = [
        [1, 2, 3, 4], 
        [3, 4, 1, 2], 
        [2, 1, 4, 3], 
        [4, 3, 2, 1]
    ]
    return SudokuBoard(solved_data, validate=False)

def get_sudoku_data() -> SudokuData:
    return [
        [2, 0, 0, 0, 8, 0, 0, 0, 0],
        [0, 6, 0, 0, 7, 0, 0, 8, 4],
        [0, 3, 0, 5, 0, 0, 2, 0, 9],
        [0, 0, 0, 1, 0, 5, 4, 0, 8],
        [0, 0, 0, 0, 0, 0, 0, 0, 0],
        [4, 0, 2, 7, 0, 6, 0, 0, 0],
        [3, 0, 1, 0, 0, 7, 0, 4, 0],
        [7, 2, 0, 0, 4, 0, 0, 6, 0],
        [0, 0, 4, 0, 1, 0, 0, 0, 3],
    ]

def get_sudoku_solved_board() -> SudokuData:
    solved_data = [
        [2, 4, 5, 9, 8, 1, 3, 7, 6],
        [1, 6, 9, 2, 7, 3, 5, 8, 4],
        [8, 3, 7, 5, 6, 4, 2, 1, 9],
        [9, 7, 6, 1, 2, 5, 4, 3, 8],
        [5, 1, 3, 4, 9, 8, 6, 2, 7],
        [4, 8, 2, 7, 3, 6, 9, 5, 1],
        [3, 9, 1, 6, 5, 7, 8, 4, 2],
        [7, 2, 8, 3, 4, 9, 1, 6, 5],
        [6, 5, 4, 8, 1, 2, 7, 9, 3]
    ]
    return SudokuBoard(solved_data, validate=False)


class TestSudokuMixin(unittest.TestCase):
    def test_find_missing_in_row(self):
        ...
    
    def test_find_missing_in_col(self):
        ...

    def test_find_missing_in_inner_square(self):
        ...
    
    def test_find_missing_in_cell(self):
        ...
    
    def test_cell_is_empty(self):
        ...
    
    def test_find_empty_cell(self):
        ...

class TestSolver(unittest.TestCase):
    """Base class to test all solvers"""
    __test__ = False
    _solver_cls = None

    def setUpClass(self):
        assert self._solver_cls is not None

        self._small_sudoku_data = get_small_sudoku_data()
        self._small_sudoku_solved_board = get_small_sudoku_solved_board()
        self._sudoku_data = get_sudoku_data()
        self._sudoku_solved_board = get_sudoku_solved_board()

    def _test_solve(self, solver_cls: Type[SudokuSolver], sudoku_data: SudokuData, sudoku_solved_board: SudokuData):
        solver = solver_cls(sudoku_data)
            
        self.assertTrue(solver.solve())
        self.assertEqual(solver.board, sudoku_solved_board)

    def test_solve(self):
        with self.subTest('Test solver with a small (4x4) board'):
            self._test_solve(self._solver_cls, self._small_sudoku_data, self._small_sudoku_solved_board)
        
        with self.subTest('Test solver with a regular (9x9) board'):
            self._test_solve(self._solver_cls, self._sudoku_data, self._sudoku_solved_board)


class TestSolverV1(TestSolver):
    __test__ = True
    _solver_cls = SudokuSolverV1


class TestSolverV2(TestSolver):
    __test__ = True
    _solver_cls = SudokuSolverV2

    def test_find_empty_cell(self):
        ...


class TestSolverV3(TestSolver):
    __test__ = True
    _solver_cls = SudokuSolverV3

    def test_find_empty_cells(self):
        ...
    
    def test_distinguish_empty_cells(self):
        ...
    
    def test_set_univoque_cells(self):
        ...
    
    def test_unset_univoque_cells(self):
        ...
