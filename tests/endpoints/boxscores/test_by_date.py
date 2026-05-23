"""Tests for `brws.endpoints.Boxscores.ByDate`."""
import pytest

from brws.endpoints.Boxscores.ByDate import ByDate
from tests.utils import check_columns, check_row

BYDATE_COLUMNS = ['Visitor', 'Visitor PTS', 'Home', 'Home PTS', 'Game Reference', 'OT']


# ---------------------------------------------------------------------------
# Happy paths
# ---------------------------------------------------------------------------
def test_by_date_modern_day():
  by_date = ByDate(3, 2, 2024, load=True, process=True)
  df = by_date.get_table()

  check_columns(df.columns, BYDATE_COLUMNS)
  assert len(df) == 6

  check_row(
      df.iloc[0], BYDATE_COLUMNS,
      ['GSW', '134', 'ATL', '141', '202402030ATL', 'OT'],
  )
  check_row(
      df.iloc[1], BYDATE_COLUMNS,
      ['SAC', '123', 'CHI', '115', '202402030CHI', None],
  )


def test_by_date_historical_day():
  by_date = ByDate(9, 2, 1947, load=True, process=True)
  df = by_date.get_table()

  check_columns(df.columns, BYDATE_COLUMNS)
  assert len(df) == 2

  check_row(
      df.iloc[0], BYDATE_COLUMNS,
      ['WSC', '67', 'CHS', '85', '194702090CHS', None],
  )
  check_row(
      df.iloc[1], BYDATE_COLUMNS,
      ['DTF', '74', 'CLR', '69', '194702090CLR', None],
  )


def test_by_date_day_with_no_games():
  by_date = ByDate(10, 10, 1910, load=True, process=True)
  df = by_date.get_table()
  assert df.empty


# ---------------------------------------------------------------------------
# Error paths
# ---------------------------------------------------------------------------
def test_by_date_rejects_invalid_calendar_date():
  # day=20, month=20 is invalid -> pandas raises before any network call.
  with pytest.raises(ValueError, match=r'month must be in 1\.\.12'):
    ByDate(20, 20, 2024, load=True, process=True)
