"""Tests for `brws.endpoints.League.Standings`."""
import pytest

from brws.endpoints.League.Rows import (
  ExpandedStandingsRow,
  TeamvsTeamRow,
)
from brws.endpoints.League.Standings import Standings
from brws.endpoints.League.Tables import StandingsTables
from brws.endpoints.types_ import Leagues
from brws.library.errors import InvalidLeague, InvalidTableName
from tests.utils import check_columns, check_tables


def _row_columns(row_cls):
  return [name for name, *_ in row_cls(html=None).columns]


EXPANDED_STANDINGS_COLUMNS = _row_columns(ExpandedStandingsRow)
TEAM_VS_TEAM_COLUMNS = _row_columns(TeamvsTeamRow)
CONFERENCE_COLUMNS = [
    'Eastern Conference', 'Wins', 'Losses', 'Win-Loss Percentage',
    'GB', 'Points Per Game', 'Opponent Points Per Game',
    'Simple Rating System',
]

NBA = Leagues.NATIONAL_BASKETBALL_ASSOCIATION
BAA = Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA

ALL_NBA_STANDINGS_TABLES = [
    StandingsTables.EASTERN_DIVISION,
    StandingsTables.WESTERN_DIVISION,
    StandingsTables.EASTERN_CONFERENCE,
    StandingsTables.WESTERN_CONFERENCE,
    StandingsTables.EXPANDED_STANDINGS,
    StandingsTables.TEAM_VS_TEAM,
]
BAA_STANDINGS_TABLES = [StandingsTables.EXPANDED_STANDINGS, StandingsTables.TEAM_VS_TEAM]


# Module-scoped so we parse the cached HTML at most once per league/year.
@pytest.fixture(scope='module')
def nba_2023_standings():
  return Standings(NBA, 2023, load=True, process=True)


@pytest.fixture(scope='module')
def baa_1947_standings():
  # BAA 1947 only has Expanded + Team-vs-Team; requesting conference / division
  # tables raises InvalidTableName because those <table> ids are missing.
  return Standings(BAA, 1947, tables=BAA_STANDINGS_TABLES, load=True, process=True)


# ---------------------------------------------------------------------------
# Happy paths
# ---------------------------------------------------------------------------
def test_standings_modern_exposes_all_six_tables(nba_2023_standings):
  check_tables(nba_2023_standings.get_tables(), ALL_NBA_STANDINGS_TABLES)


@pytest.mark.parametrize(
    'table',
    [StandingsTables.EASTERN_CONFERENCE, StandingsTables.WESTERN_CONFERENCE],
)
def test_standings_modern_conference_tables_have_15_teams(nba_2023_standings, table):
  df = nba_2023_standings.get_table(table)
  assert len(df) == 15
  # Both conferences share the same 8 columns (just the first one is renamed).
  assert len(df.columns) == 8


def test_standings_modern_expanded_first_row(nba_2023_standings):
  df = nba_2023_standings.get_table(StandingsTables.EXPANDED_STANDINGS)
  check_columns(df.columns, EXPANDED_STANDINGS_COLUMNS)
  assert len(df) == 30

  first = df.iloc[0]
  assert first['Team'] == 'Milwaukee Bucks'
  assert first['Overall'] == '58-24'
  assert first['Home'] == '32-9'
  assert first['Road'] == '26-15'


def test_standings_modern_team_vs_team_shape(nba_2023_standings):
  df = nba_2023_standings.get_table(StandingsTables.TEAM_VS_TEAM)
  assert df.shape == (30, len(TEAM_VS_TEAM_COLUMNS))
  check_columns(df.columns, TEAM_VS_TEAM_COLUMNS)


def test_standings_historical_only_returns_requested_tables(baa_1947_standings):
  check_tables(baa_1947_standings.get_tables(), BAA_STANDINGS_TABLES)


def test_standings_historical_expanded_first_team(baa_1947_standings):
  df = baa_1947_standings.get_table(StandingsTables.EXPANDED_STANDINGS)
  assert len(df) == 11
  first = df.iloc[0]
  assert first['Team'] == 'Washington Capitols'
  assert first['Overall'] == '49-11'


# ---------------------------------------------------------------------------
# Error paths
# ---------------------------------------------------------------------------
def test_baa_is_invalid_outside_its_window():
  # BAA was active 1947-1949, so 2023 is well outside its range.
  with pytest.raises(InvalidLeague, match='League BAA is invalid'):
    Standings(BAA, 2023, load=True)


def test_standings_get_table_with_missing_table_raises():
  # Load only one table so the others are absent from `_data`.
  standings = Standings(
      NBA, 2023,
      tables=[StandingsTables.EXPANDED_STANDINGS],
      load=True, process=True,
  )

  with pytest.raises(InvalidTableName, match='Table name confs_standings_E is invalid'):
    standings.get_table(StandingsTables.EASTERN_CONFERENCE)
