import itertools
from typing import TypeAlias

from src.board import SudokuBoard, SudokuData, SudokuIndex, SudokuValue
from src.cell import EmptyCell
from src.exception import InputValueError


SudokuInput: TypeAlias = SudokuBoard | SudokuData


class SudokuValidator:
    def __init__(self, input: SudokuInput):
        if not isinstance(input, SudokuBoard):
            input = SudokuBoard(input)

        self._board = input
        self._valid_values = set(range(1, self.board_size + 1))
        self._validate_input_values()

    def _validate_input_values(self):
        _valid_values_with_empty = set((*self._valid_values, EmptyCell._VALUE))

        for row in self._board:
            if any(row_value not in _valid_values_with_empty for row_value in row):
                raise InputValueError(f'Input values must be one of {_valid_values_with_empty}')
            
    @property
    def board(self) -> SudokuBoard:
        return self._board
    
    @property
    def board_size(self) -> SudokuBoard:
        return self._board._size
    
    @property
    def block_size(self) -> SudokuBoard:
        return self._board._block_size
    
    @property
    def valid_values(self):
        return self._valid_values
    
    def _is_index_valid(self, index: SudokuIndex) -> bool:
        empty_cell_value = EmptyCell._VALUE
        n_different_values = len(set(index).difference([empty_cell_value]))
        n_missing_values = sum(value == empty_cell_value for value in index)
        return n_different_values + n_missing_values == self.board_size
    
    def _is_row_valid(self, row_n: int) -> bool:
        return self._is_index_valid(self.board[row_n, :])
    
    def _is_col_valid(self, col_n: int) -> bool:
        return self._is_index_valid(self.board[:, col_n])
    
    def _find_block(self, row_n, col_n) -> SudokuBoard:
        def _find_block_idx_slice(idx_n: int) -> slice:
            inner_sq_idx_n = idx_n // self.block_size
            return slice(inner_sq_idx_n * self.block_size, (inner_sq_idx_n + 1) * self.block_size)
    
        block_row_slice = _find_block_idx_slice(row_n)
        block_col_slice = _find_block_idx_slice(col_n)
        block = self._board[block_row_slice, block_col_slice]
        return SudokuBoard(block, validate=False)

    
    def _is_block_valid(self, row_n: int, col_n: int) -> bool:
        block = self._find_block(row_n, col_n)
        return self._is_index_valid(block.flatten())
    
    def is_valid(self) -> bool:
        if not all(self._is_row_valid(row_n) for row_n in range(self.board_size)):
            return False
        
        if not all(self._is_col_valid(col_n) for col_n in range(self.board_size)):
            return False
        
        block_combinations = itertools.product(range(0, self.board_size, 2), range(0, self.board_size, 2))
        if not all(self._is_block_valid(row_n, col_n) for row_n, col_n in block_combinations):
            return False
        
        return True
    
    def _is_value_in_index_valid(self, index: SudokuIndex, value: SudokuValue) -> bool:
        return value not in index
    
    def _is_value_in_row_valid(self, row_n: int, value: SudokuValue) -> bool:
        row = self.board[row_n]
        return self._is_value_in_index_valid(row, value)
    
    def _is_value_in_col_valid(self, col_n: int, value: SudokuValue) -> bool:
        col = self.board[:, col_n]
        return self._is_value_in_index_valid(col, value)
    
    def _is_value_in_block_valid(self, row_n: int, col_n: int, value: SudokuValue) -> bool:
        block = self._find_block(row_n, col_n)
        return self._is_value_in_index_valid(block.flatten(), value)
    
    def is_value_in_cell_valid(self, row_n: int, col_n: int, value: SudokuValue) -> bool:
        if not self._is_value_in_row_valid(row_n, value):
            return False
        
        if not self._is_value_in_col_valid(col_n, value):
            return False
        
        if not self._is_value_in_block_valid(row_n, col_n, value):
            return False
        
        return True
