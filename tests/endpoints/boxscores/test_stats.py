"""Tests for `brws.endpoints.Boxscores.Stats`."""
import pytest
import requests

from brws.endpoints.Boxscores.Rows import (
  AdvancedBoxScoreRow,
  BasicBoxScoreRow,
)
from brws.endpoints.Boxscores.Stats import Stats
from brws.library.errors import InvalidTableName
from tests.utils import check_columns, check_row, check_tables

BASE_URL = 'https://www.basketball-reference.com'

# Stats DataFrames are built by `BasicBoxScoreRow.to_dict` /
# `AdvancedBoxScoreRow.to_dict`, which prepend these metadata fields to
# whatever the row's `columns` property declares. Deriving the expected
# column lists from the production row classes means the tests stay in sync
# whenever a new stat is added.
_STATS_METADATA_COLUMNS = ['Game Reference', 'Team', 'Period', 'Starter']


def _row_columns(row_cls):
  return [name for name, *_ in row_cls(html=None).columns]


BASIC_COLUMNS = _STATS_METADATA_COLUMNS + _row_columns(BasicBoxScoreRow)
ADVANCED_COLUMNS = _STATS_METADATA_COLUMNS + _row_columns(AdvancedBoxScoreRow)

ALL_PERIODS = ['game', 'q1', 'q2', 'h1', 'q3', 'q4', 'h2']


# Module-scoped so we parse the cached HTML at most once per game.
@pytest.fixture(scope='module')
def modern_game():
  return Stats('202401170TOR', load=True, process=True)


@pytest.fixture(scope='module')
def play_in_game():
  return Stats('202304140MIN', load=True, process=True)


@pytest.fixture(scope='module')
def historical_game():
  return Stats('194611030CLR', load=True, process=True)


# ---------------------------------------------------------------------------
# Regular-season game
# ---------------------------------------------------------------------------
def test_modern_game_exposes_basic_advanced_scores(modern_game):
  check_tables(modern_game.get_tables(), ['basic', 'advanced', 'scores'])


def test_modern_game_scores(modern_game):
  assert modern_game.get_table('scores') == ['24-17', '16-25']


def test_modern_game_basic_shape_and_columns(modern_game):
  basic = modern_game.get_table('basic')

  check_columns(basic.columns, BASIC_COLUMNS)
  assert sorted(basic['Team'].unique()) == ['MIA', 'TOR']
  assert sorted(basic['Period'].unique()) == sorted(ALL_PERIODS)
  # 12 players × 2 teams × 7 periods (game + 4 quarters + 2 halves)
  assert len(basic) == 168


def test_modern_game_basic_first_starter(modern_game):
  basic = modern_game.get_table('basic')
  mia_game = basic[(basic['Team'] == 'MIA') & (basic['Period'] == 'game')].iloc[0]

  expected = {
      'Game Reference': '202401170TOR',
      'Team': 'MIA',
      'Period': 'game',
      'Starter': True,
      'Player Name': 'Bam Adebayo',
      'Player Reference': 'adebaba01',
      'MP': '35:49',
      'FG': '7', 'FGA': '13', 'FG%': '.538',
      '3P': '0', '3PA': '0', '3P%': None,
      'FT': '2', 'FTA': '3', 'FT%': '.667',
      'ORB': '1', 'DRB': '4', 'TRB': '5',
      'AST': '4', 'STL': '1', 'BLK': '0',
      'TOV': '2', 'PF': '3', 'PTS': '16',
      '+/-': '-23', 'Reason': None,
  }
  check_row(mia_game, expected.keys(), list(expected.values()))


def test_modern_game_advanced_shape_and_columns(modern_game):
  advanced = modern_game.get_table('advanced')

  check_columns(advanced.columns, ADVANCED_COLUMNS)
  # Advanced box scores only have one row per player for the full game.
  assert sorted(advanced['Period'].unique()) == ['game']
  assert len(advanced) == 24


# ---------------------------------------------------------------------------
# Play-in game (no running-series scores in the scorebox)
# ---------------------------------------------------------------------------
def test_play_in_game_has_no_scores(play_in_game):
  tables = list(play_in_game.get_tables())
  assert 'basic' in tables and 'advanced' in tables
  assert play_in_game.get_table('scores') is None


def test_play_in_game_basic_first_starter(play_in_game):
  basic = play_in_game.get_table('basic')
  okc_game = basic[(basic['Team'] == 'OKC') & (basic['Period'] == 'game')].iloc[0]

  expected = {
      'Game Reference': '202304140MIN',
      'Team': 'OKC',
      'Period': 'game',
      'Starter': True,
      'Player Name': 'Luguentz Dort',
      'Player Reference': 'dortlu01',
      'MP': '36:15',
      'FG': '6', 'FGA': '14', 'FG%': '.429',
      '3P': '4', '3PA': '8', '3P%': '.500',
      'FT': '1', 'FTA': '2', 'FT%': '.500',
      'ORB': '2', 'DRB': '6', 'TRB': '8',
      'AST': '3', 'STL': '2', 'BLK': '0',
      'TOV': '1', 'PF': '3', 'PTS': '17',
      '+/-': '-14', 'Reason': None,
  }
  check_row(okc_game, expected.keys(), list(expected.values()))


# ---------------------------------------------------------------------------
# Very old game (only a 'game' period; no advanced stats; no Starter)
# ---------------------------------------------------------------------------
def test_historical_game_scores(historical_game):
  assert historical_game.get_table('scores') == ['0-2', '1-0']


def test_historical_game_has_only_game_period(historical_game):
  basic = historical_game.get_table('basic')
  advanced = historical_game.get_table('advanced')

  assert sorted(basic['Period'].unique()) == ['game']
  assert advanced.empty


@pytest.mark.parametrize(
    ('team', 'roster_size', 'first_player', 'first_player_pts'),
    [
        ('TRH', 11, 'George Nostrand', '17'),
        ('CLR', 10, 'Frankie Baumholtz', '25'),
    ],
)
def test_historical_game_per_team_roster(
    historical_game, team, roster_size, first_player, first_player_pts
):
  basic = historical_game.get_table('basic')
  team_rows = basic[basic['Team'] == team]

  assert len(team_rows) == roster_size

  first_row = team_rows.iloc[0]
  assert first_row['Player Name'] == first_player
  assert first_row['PTS'] == first_player_pts
  # Old box scores don't distinguish starters from bench.
  assert first_row['Starter'] is None


# ---------------------------------------------------------------------------
# Error paths
# ---------------------------------------------------------------------------
def test_stats_get_table_with_unknown_name_raises():
  game = Stats('202401170TOR', load=True, process=True)
  with pytest.raises(InvalidTableName, match='Table name does-not-exist is invalid'):
    game.get_table('does-not-exist')


# Network-dependent: exercises the real basketball-reference.com error
# response. Kept resilient to incidental status codes such as 429 by
# asserting only that an HTTP error is raised against the expected URL.
def test_stats_with_unknown_game_reference_raises_http_error():
  with pytest.raises(requests.exceptions.HTTPError) as exc_info:
    Stats('1234', load=False, process=True)

  response = exc_info.value.response
  assert response.url == f'{BASE_URL}/boxscores/1234.html'
  assert 400 <= response.status_code < 500
