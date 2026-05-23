import math
from typing import Iterable, Sequence


def check_row(row, columns: Iterable[str], expected: Sequence) -> None:
  """Assert that a DataFrame row matches `expected` value-by-value.

  Parameters
  ----------
  row:
      A pandas Series (typically produced by ``df.iloc[i]``).
  columns:
      The column labels to inspect, in the same order as ``expected``.
  expected:
      The expected scalar values, in the same order as ``columns``.
  """
  columns = list(columns)
  assert len(columns) == len(expected), (
      f'column/expected length mismatch: {len(columns)} != {len(expected)}'
  )
  for column, value in zip(columns, expected):
    assert row[column] == value, (
        f'column {column!r}: got {row[column]!r}, expected {value!r}'
    )


def check_row_with_nan(
    row, columns: Iterable[str], expected: Sequence, nans: Iterable[int]
) -> None:
  """Like :func:`check_row` but allow specific positions to be NaN.

  Parameters
  ----------
  nans:
      Indices into ``columns`` whose values are expected to be NaN in both
      ``row`` and ``expected``.
  """
  columns = list(columns)
  nans = set(nans)
  assert len(columns) == len(expected), (
      f'column/expected length mismatch: {len(columns)} != {len(expected)}'
  )
  for i, (column, value) in enumerate(zip(columns, expected)):
    if i in nans:
      assert math.isnan(row[column]), f'column {column!r} expected NaN, got {row[column]!r}'
      assert math.isnan(value), f'expected[{i}] should be NaN'
      continue
    assert row[column] == value, (
        f'column {column!r}: got {row[column]!r}, expected {value!r}'
    )


def check_columns(columns: Iterable[str], expected: Iterable[str]) -> None:
  """Assert that ``columns`` and ``expected`` contain the same labels."""
  columns = list(columns)
  expected = list(expected)
  assert len(columns) == len(expected), (
      f'column count mismatch: {len(columns)} != {len(expected)}'
  )
  missing = set(expected) - set(columns)
  unexpected = set(columns) - set(expected)
  assert not missing and not unexpected, (
      f'columns mismatch (missing={missing}, unexpected={unexpected})'
  )


def check_tables(tables: Iterable[str], expected: Iterable[str]) -> None:
  """Assert that the set of ``tables`` exactly matches ``expected``."""
  tables = list(tables)
  expected = list(expected)
  assert len(tables) == len(expected), (
      f'table count mismatch: {len(tables)} != {len(expected)}'
  )
  missing = set(expected) - set(tables)
  unexpected = set(tables) - set(expected)
  assert not missing and not unexpected, (
      f'tables mismatch (missing={missing}, unexpected={unexpected})'
  )
