import itertools
import math
from typing import Self, TypeAlias

from src.exception import ForbiddenItemSettingError, InputDimensionError, InputSizeError


SudokuValue: TypeAlias = int
SudokuIndex: TypeAlias = list[SudokuValue, ...]
SudokuData: TypeAlias = list[SudokuIndex, ...]
SudokuIndexRepr: TypeAlias = list[str, ...]
SudokuDataRepr: TypeAlias = list[SudokuIndexRepr, ...]


class SudokuBoard:
    """
    Minimum implementation of a 2D squared container to ease cell access

    TO CONSIDER: validate dimensions on __getitem__ and __setitem__ calls
    """
    _VALID_BOARD_SIZES = (4, 9)

    def __init__(self, data: SudokuData, *, validate: bool = True):
        if validate:
            self._validate_input_dimension(data)
            self._validate_input_size(data)

        self._data = data
        self._size = len(data)
        self._block_size = int(math.sqrt(self._size))

    def copy(self) -> Self:
        # no need to validate input, since it already should be validated
        return SudokuBoard(self._data, validate=False)

    def flatten(self) -> SudokuIndex:
        return [value for value in itertools.chain.from_iterable(self._data)]
    
    @property
    def data(self):
        return self._data
    
    @property
    def size(self):
        return self._size

    @classmethod
    def _validate_input_dimension(cls, data):
        col_size = len(data)
        if any(col_size != len(row) for row in data):
            raise InputDimensionError('Input data must be a square 2D array.')
        
    def _validate_input_size(self, data):
        if len(data) not in self._VALID_BOARD_SIZES:
            raise InputSizeError(f'Board must be a 2D array of sizes {self._VALID_BOARD_SIZES}')

    def __eq__(self, other: Self) -> bool:
        if not isinstance(other, SudokuBoard):
            raise ValueError(f"Cannot compare SudokuBoard with {type(other)}")
        
        return self.data == other.data

    def __getitem__(self, indices) -> SudokuValue | SudokuIndex | Self:
        if isinstance(indices, int):
            return self._data[indices]
                
        rows, cols = indices
        
        if isinstance(rows, slice):
            return [row[cols] for row in self._data[rows]]

        return self._data[rows][cols]
        
    def __setitem__(self, indices, value):
        if not isinstance(value, int):
            raise ForbiddenItemSettingError(f'Can only set integer as cell values, but {value} was passed')           
        
        row, col = indices
        if not isinstance(row, int) or not isinstance(col, int):
            raise ForbiddenItemSettingError('Value setting is only allowed at cell-wise level')
                
        self._data[row][col] = value
                
    def __len__(self):
        return self._size
    
    def __iter__(self):
        return self._data.__iter__()
    
    def __repr__(self) -> str:
        def _add_col_separator(row: SudokuIndex) -> SudokuIndexRepr:
            row_repr = []
            for idx, item in enumerate(row):
                if idx % self._block_size == 0:
                    row_repr.append('|')
                row_repr.append(str(item))
            else:
                row_repr.append('|')

            return row_repr
        
        def _add_row_separator(raw_data_repr: SudokuDataRepr) -> SudokuDataRepr:
            block_separator = '-'*(self._block_size*2 + 1)
            col_separator = '+' + '+'.join([block_separator for _ in range(self._block_size)]) + '+'

            data_repr = []
            for idx, row_repr in enumerate(raw_data_repr):
                if idx % self._block_size == 0:
                    data_repr.append(col_separator)
                data_repr.append(row_repr)
            else:
                data_repr.append(col_separator)

            return data_repr
        
        raw_data_repr = [' '.join(_add_col_separator(row)) for row in self._data]
        data_repr = _add_row_separator(raw_data_repr)
        return '\n'.join(data_repr)
