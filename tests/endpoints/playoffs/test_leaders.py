"""Tests for `brws.endpoints.Playoffs.Leaders`."""
import pytest

from brws.endpoints.Playoffs.Leaders import Leaders
from brws.endpoints.types_ import Leagues
from brws.library.errors import InvalidLeague


BAA = Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA
NBA = Leagues.NATIONAL_BASKETBALL_ASSOCIATION


# ---------------------------------------------------------------------------
# Happy paths
# ---------------------------------------------------------------------------
def test_playoffs_leaders():
  leaders = Leaders(NBA, 2023, load=True)
  df = leaders.get_table()

  assert len(df) > 0

  first_row = df.iloc[0]
  assert len(first_row) > 0


def test_playoffs_leaders_old():
  leaders = Leaders(BAA, 1947, load=True)
  df = leaders.get_table()

  assert len(df) > 0

  first_row = df.iloc[0]
  assert len(first_row) > 0


# ---------------------------------------------------------------------------
# Error paths
# ---------------------------------------------------------------------------
def test_baa_is_invalid_outside_its_window():
  # BAA played only 1947-1949, so any modern year is out of range and
  # the endpoint must reject it before any network call is attempted.
  with pytest.raises(InvalidLeague, match='League BAA is invalid'):
    Leaders(BAA, 2023, load=True)
