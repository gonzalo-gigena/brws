"""Tests for `brws.endpoints.League.Leaders`."""
import pytest

from brws.endpoints.League.Leaders import Leaders
from brws.endpoints.types_ import Leagues
from brws.library.errors import InvalidLeague
from tests.utils import check_columns

LEADERS_COLUMNS = ['Type', 'Player Name', 'Player Reference', 'Value']

NBA = Leagues.NATIONAL_BASKETBALL_ASSOCIATION
BAA = Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA


# Module-scoped so we parse the cached HTML at most once per league/year.
@pytest.fixture(scope='module')
def nba_2023_leaders():
  return Leaders(NBA, 2023, load=True, process=True)


@pytest.fixture(scope='module')
def baa_1947_leaders():
  return Leaders(BAA, 1947, load=True, process=True)


# ---------------------------------------------------------------------------
# Happy paths
# ---------------------------------------------------------------------------
def test_leaders_modern_columns_and_shape(nba_2023_leaders):
  df = nba_2023_leaders.get_table()
  check_columns(df.columns, LEADERS_COLUMNS)
  assert len(df) == 50


def test_leaders_modern_first_row_is_points_leader(nba_2023_leaders):
  df = nba_2023_leaders.get_table()
  first = df.iloc[0]
  assert first['Type'] == 'Points'
  assert first['Player Name'] == 'Jayson Tatum'
  assert first['Player Reference'] == 'tatumja01'
  # The 'Value' cell contains a leading space coming from the source HTML.
  assert first['Value'].strip() == '2225'


def test_leaders_historical_first_row_is_points_leader(baa_1947_leaders):
  df = baa_1947_leaders.get_table()
  assert len(df) == 20
  first = df.iloc[0]
  assert first['Type'] == 'Points'
  assert first['Player Name'] == 'Joe Fulks'
  assert first['Player Reference'] == 'fulksjo01'


# ---------------------------------------------------------------------------
# Error paths
# ---------------------------------------------------------------------------
def test_baa_is_invalid_outside_its_window():
  # BAA was active 1947-1949, so 2023 is well outside its range.
  with pytest.raises(InvalidLeague, match='League BAA is invalid'):
    Leaders(BAA, 2023, load=True)
