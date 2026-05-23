"""Tests for `brws.endpoints.League.Coaches`."""
import pytest

from brws.endpoints.League.Coaches import Coaches
from brws.endpoints.League.Rows import CoachesRow
from brws.endpoints.types_ import Leagues
from brws.library.errors import InvalidLeague
from tests.utils import check_columns


def _row_columns(row_cls):
  return [name for name, *_ in row_cls(html=None).columns]


COACHES_COLUMNS = _row_columns(CoachesRow)

NBA = Leagues.NATIONAL_BASKETBALL_ASSOCIATION
BAA = Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA


# Module-scoped so we parse the cached HTML at most once per league/year.
@pytest.fixture(scope='module')
def nba_2023_coaches():
  return Coaches(NBA, 2023, load=True, process=True)


@pytest.fixture(scope='module')
def baa_1947_coaches():
  return Coaches(BAA, 1947, load=True, process=True)


# ---------------------------------------------------------------------------
# Happy paths
# ---------------------------------------------------------------------------
def test_coaches_modern_columns(nba_2023_coaches):
  check_columns(nba_2023_coaches.get_table().columns, COACHES_COLUMNS)


def test_coaches_modern_first_coach(nba_2023_coaches):
  first = nba_2023_coaches.get_table().iloc[0]
  assert first['Coach Name'] == 'Nate McMillan'
  assert first['Coach Reference'] == 'mcmilna01c'
  assert first['Team'] == 'ATL'


def test_coaches_historical_first_coach(baa_1947_coaches):
  df = baa_1947_coaches.get_table()
  check_columns(df.columns, COACHES_COLUMNS)
  first = df.iloc[0]
  assert first['Coach Name'] == 'John Russell'
  assert first['Coach Reference'] == 'russejo99c'
  assert first['Team'] == 'BOS'
  # Old coaches don't have playoff stats logged.
  assert first['Playoffs Career G'] is None


# ---------------------------------------------------------------------------
# Error paths
# ---------------------------------------------------------------------------
def test_baa_is_invalid_outside_its_window():
  # BAA was active 1947-1949, so 2023 is well outside its range.
  with pytest.raises(InvalidLeague, match='League BAA is invalid'):
    Coaches(BAA, 2023, load=True)
