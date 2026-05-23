"""Tests for `brws.endpoints.Playoffs.Summary`."""
import pytest

from brws.endpoints.Playoffs.Summary import Summary
from brws.endpoints.Playoffs.Tables import SummaryTables
from brws.endpoints.types_ import Leagues
from brws.library.errors import InvalidLeague


BAA = Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA
NBA = Leagues.NATIONAL_BASKETBALL_ASSOCIATION


# ---------------------------------------------------------------------------
# Happy paths
# ---------------------------------------------------------------------------
def test_playoffs_summary():
  summary = Summary(NBA, 2023, load=True)
  df = summary.get_table(SummaryTables.SERIES)

  assert len(df) > 0

  columns = df.columns
  assert 'Game Reference' in columns
  assert 'Series' in columns

  first_row = df.iloc[0]
  assert len(first_row) > 0


def test_playoffs_summary_old():
  summary = Summary(BAA, 1947, load=True)
  df = summary.get_table(SummaryTables.SERIES)

  assert len(df) > 0

  columns = df.columns
  assert 'Game Reference' in columns
  assert 'Series' in columns

  first_row = df.iloc[0]
  assert len(first_row) > 0


# ---------------------------------------------------------------------------
# Error paths
# ---------------------------------------------------------------------------
def test_baa_is_invalid_outside_its_window():
  # BAA played only 1947-1949, so any modern year is out of range and
  # the endpoint must reject it before any network call is attempted.
  with pytest.raises(InvalidLeague, match='League BAA is invalid'):
    Summary(BAA, 2023, load=True)
