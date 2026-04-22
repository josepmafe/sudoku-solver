import abc

from src.cell import EmptyCell
from src.validator import SudokuValidator


class SudokuMixin(SudokuValidator):
    """Contains common operations for all solvers"""
    def _find_missing_in_row(self, row_n: int) -> set:
        return self._valid_values.difference(self.board[row_n, :])
    
    def _find_missing_in_col(self, col_n: int) -> set:
        return self._valid_values.difference(self.board[:, col_n])
    
    def _find_missing_in_inner_square(self, row_n: int, col_n: int) -> set:
        block = self._find_block(row_n, col_n)
        return self._valid_values.difference(block.flatten())
    
    def _find_missing_in_cell(self, row_n: int, col_n: int) -> set[int]:
        missing_in_row = self._find_missing_in_row(row_n)
        missing_in_col = self._find_missing_in_col(col_n)
        missing_in_sq = self._find_missing_in_inner_square(row_n, col_n)

        return missing_in_row.intersection(missing_in_col).intersection(missing_in_sq)
    
    def _cell_is_empty(self, row_n, col_n):
        return self.board[row_n, col_n] == EmptyCell._VALUE
    
    def _find_empty_cell(self) -> tuple:
        for row_n in range(self.board_size):
            for col_n in range(self.board_size):
                if self._cell_is_empty(row_n, col_n):
                    return (row_n, col_n)

        return ()


class SudokuSolver(SudokuMixin, metaclass=abc.ABCMeta):
    """Base and abstract class for all solvers."""  
    def _set_cell_value(self, row_n, col_n, value):
        self._board[row_n, col_n] = value

    def _unset_cell_value(self, row_n, col_n):
        self._board[row_n, col_n] = EmptyCell._VALUE
    
    @abc.abstractmethod
    def solve(self) -> bool:
        ...


class SudokuSolverV1(SudokuSolver):
    """Plain backtracking and recursivity"""
    def solve(self) -> bool:
        cell = self._find_empty_cell()

        # if there are no empty cells, we have finished
        if not cell:
            return True
        
        row_n, col_n = cell
        for value in self._valid_values:
            if self.is_value_in_cell_valid(row_n, col_n, value):
                self._set_cell_value(row_n, col_n, value)

                if self.solve():
                    return True
                
                self._unset_cell_value(row_n, col_n)

        return False
    

class SudokuSolverV2(SudokuSolverV1):
    """
    Based on V1, but with a targeted cell search: it uses the "best cell", i.e., 
    the one with less possible moves for every recursive call
    """
    def _find_empty_cell(self) -> tuple:
        empty_cells = []
        for row_n in range(self.board_size):
            for col_n in range(self.board_size):
                if self._cell_is_empty(row_n, col_n):
                    empty_cells.append([(row_n, col_n), self._find_missing_in_cell(row_n, col_n)])
        
        if not empty_cells:
             return ()
        
        best_empty_cell = sorted(
            empty_cells, key = lambda x: len(x[1])
        )[0]
        return best_empty_cell[0]


class SudokuSolverV3(SudokuSolver):
    """Set univoque cells at each recursive call"""
    def _find_empty_cells(self) -> list[tuple]:
        empty_cells = []
        for row_n in range(self.board_size):
            for col_n in range(self.board_size):
                if self._cell_is_empty(row_n, col_n):
                    empty_cells.append((row_n, col_n))
        
        return empty_cells
    
    def _distinguish_empty_cells(self, empty_cells: list[tuple]) -> tuple[dict[tuple, int], list[tuple]]:
        univoque_cells = {}
        backtraking_cells = []

        for row_n, col_n in empty_cells:
            missing_values_in_cell = self._find_missing_in_cell(row_n, col_n)
            if len(missing_values_in_cell) == 1:
                univoque_cells[(row_n, col_n)] = missing_values_in_cell.pop()
            else:
                backtraking_cells.append((row_n, col_n))
        
        return univoque_cells, backtraking_cells
    
    def _set_univoque_cells(self, univoque_cells: dict[tuple, int]):
        for (row_n, col_n), value in univoque_cells.items():
            self._set_cell_value(row_n, col_n, value)
    
    def _unset_univoque_cells(self, univoque_cells: dict[tuple, int]):
        for (row_n, col_n) in univoque_cells:
            self._unset_cell_value(row_n, col_n)
    
    def solve(self) -> bool:
        empty_cells = self._find_empty_cells()

        # if there are no empty cells, we have finished
        if not empty_cells:
            return True
        
        univoque_cells, backtraking_cells = self._distinguish_empty_cells(empty_cells)
        self._set_univoque_cells(univoque_cells)
        
        if backtraking_cells:
            row_n, col_n = backtraking_cells.pop()
            for value in self._valid_values:
                if self.is_value_in_cell_valid(row_n, col_n, value):
                    self._set_cell_value(row_n, col_n, value)

                    if self.solve():
                        return True
                    
                    self._unset_cell_value(row_n, col_n)

        self._unset_univoque_cells(univoque_cells)
        
        return False