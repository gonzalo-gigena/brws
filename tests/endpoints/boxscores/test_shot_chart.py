"""Tests for `brws.endpoints.Boxscores.ShotChart`."""
import pytest
import requests

from brws.endpoints.Boxscores.ShotChart import ShotChart
from brws.endpoints.types_ import Team
from brws.library.errors import InvalidTableName
from tests.utils import check_columns, check_row

BASE_URL = 'https://www.basketball-reference.com'

SHOTCHART_COLUMNS = [
    'Team', 'Player Name', 'Player Reference', 'Top', 'Left',
    'Period', 'Time Remaining', 'Shot', 'Distance', 'Points', 'Score',
]


# Module-scoped so we parse the cached HTML at most once per game.
@pytest.fixture(scope='module')
def shot_chart():
  return ShotChart('202402040OKC', load=True, process=True)


# ---------------------------------------------------------------------------
# Happy paths
# ---------------------------------------------------------------------------
def test_shot_chart_columns_and_team_totals(shot_chart):
  df = shot_chart.get_table()

  check_columns(df.columns, SHOTCHART_COLUMNS)
  assert sorted(df['Team'].unique()) == ['OKC', 'TOR']
  assert (df['Team'] == 'OKC').sum() == 110
  assert (df['Team'] == 'TOR').sum() == 101
  assert len(df) == 211


def test_shot_chart_first_okc_shot(shot_chart):
  df = shot_chart.get_table()
  first_okc = df[df['Team'] == 'OKC'].iloc[0]

  expected = {
      'Team': 'OKC',
      'Player Name': 'Luguentz Dort',
      'Player Reference': 'dortlu01',
      'Top': 238,
      'Left': 103,
      'Period': 'q1',
      'Time Remaining': '11:43',
      'Shot': 'miss',
      'Distance': '25',
      'Points': '3',
      'Score': '0-0',
  }
  check_row(first_okc, expected.keys(), list(expected.values()))


# ---------------------------------------------------------------------------
# Error paths
# ---------------------------------------------------------------------------
@pytest.mark.parametrize('bogus_table', ['OKC', Team.DENVER_NUGGETS])
def test_shot_chart_get_table_with_any_name_raises(bogus_table):
  # ShotChart stores a single DataFrame, so *any* table name is invalid.
  shot_chart = ShotChart('202402040OKC', load=True, process=True)
  expected = f'Table name {bogus_table} is invalid'
  with pytest.raises(InvalidTableName, match=expected):
    shot_chart.get_table(bogus_table)


# Network-dependent: exercises the real basketball-reference.com error
# response. Kept resilient to incidental status codes such as 429 by
# asserting only that an HTTP error is raised against the expected URL.
def test_shot_chart_unavailable_for_old_games_raises_http_error():
  with pytest.raises(requests.exceptions.HTTPError) as exc_info:
    ShotChart('194611080TRH', load=False, process=True)

  response = exc_info.value.response
  assert response.url == f'{BASE_URL}/boxscores/shot-chart/194611080TRH.html'
  assert 400 <= response.status_code < 500
