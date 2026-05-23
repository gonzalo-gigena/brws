"""Tests for the shared test helpers in :mod:`tests.utils`."""
import math

import pandas as pd
import pytest

from tests.utils import check_columns, check_row, check_row_with_nan, check_tables


@pytest.fixture
def sample_row():
  df = pd.DataFrame(
      [
          {'Player': 'Alice', 'PTS': 30, 'Reb': float('nan')},
          {'Player': 'Bob', 'PTS': 20, 'Reb': 5},
      ]
  )
  return df.iloc[0]


# ---------------------------------------------------------------------------
# check_row
# ---------------------------------------------------------------------------
class TestCheckRow:
  def test_matching_row_passes(self, sample_row):
    check_row(sample_row, ['Player', 'PTS'], ['Alice', 30])

  def test_value_mismatch_fails(self, sample_row):
    with pytest.raises(AssertionError, match=r"column 'PTS'"):
      check_row(sample_row, ['Player', 'PTS'], ['Alice', 99])

  def test_length_mismatch_fails(self, sample_row):
    with pytest.raises(AssertionError, match='column/expected length mismatch'):
      check_row(sample_row, ['Player'], ['Alice', 30])

  def test_accepts_iterable_columns(self, sample_row):
    check_row(sample_row, iter(['Player', 'PTS']), ['Alice', 30])


# ---------------------------------------------------------------------------
# check_row_with_nan
# ---------------------------------------------------------------------------
class TestCheckRowWithNan:
  def test_passes_when_nan_positions_match(self, sample_row):
    check_row_with_nan(
        sample_row,
        ['Player', 'PTS', 'Reb'],
        ['Alice', 30, math.nan],
        nans=[2],
    )

  def test_fails_when_expected_value_isnt_nan_at_nan_index(self, sample_row):
    with pytest.raises(AssertionError, match='expected'):
      check_row_with_nan(
          sample_row,
          ['Player', 'PTS', 'Reb'],
          ['Alice', 30, 5],
          nans=[2],
      )

  def test_fails_when_actual_value_isnt_nan_at_nan_index(self, sample_row):
    row = sample_row.copy()
    row['Reb'] = 7
    with pytest.raises(AssertionError, match='expected NaN'):
      check_row_with_nan(
          row,
          ['Player', 'PTS', 'Reb'],
          ['Alice', 30, math.nan],
          nans=[2],
      )

  def test_non_nan_positions_still_compared(self, sample_row):
    with pytest.raises(AssertionError, match=r"column 'PTS'"):
      check_row_with_nan(
          sample_row,
          ['Player', 'PTS', 'Reb'],
          ['Alice', 99, math.nan],
          nans=[2],
      )


# ---------------------------------------------------------------------------
# check_columns
# ---------------------------------------------------------------------------
class TestCheckColumns:
  def test_exact_match_passes(self):
    check_columns(['A', 'B', 'C'], ['A', 'B', 'C'])

  def test_order_does_not_matter(self):
    check_columns(['C', 'A', 'B'], ['A', 'B', 'C'])

  def test_fails_on_missing_and_unexpected_column(self):
    # Same length, but disjoint membership -> both 'missing' and 'unexpected'
    # are reported in the failure message.
    with pytest.raises(AssertionError, match='missing=.*unexpected='):
      check_columns(['A', 'B', 'Z'], ['A', 'B', 'C'])

  def test_fails_on_length_mismatch(self):
    with pytest.raises(AssertionError, match='column count mismatch'):
      check_columns(['A'], ['A', 'B'])


# ---------------------------------------------------------------------------
# check_tables
# ---------------------------------------------------------------------------
class TestCheckTables:
  def test_exact_match_passes(self):
    check_tables(['basic', 'advanced'], ['basic', 'advanced'])

  def test_order_does_not_matter(self):
    check_tables(['advanced', 'basic'], ['basic', 'advanced'])

  def test_fails_on_missing_and_unexpected_table(self):
    with pytest.raises(AssertionError, match='missing=.*unexpected='):
      check_tables(['basic', 'mystery'], ['basic', 'advanced'])

  def test_fails_on_length_mismatch(self):
    with pytest.raises(AssertionError, match='table count mismatch'):
      check_tables(['basic'], ['basic', 'advanced'])
