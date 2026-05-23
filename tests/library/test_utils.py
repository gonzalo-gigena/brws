import pandas as pd
import pytest

from brws.endpoints.types_ import Leagues
from brws.library.errors import InvalidTableName
from brws.library.utils import (
  data_from_file_name,
  data_from_table_name,
  get_date,
  get_leagues,
  get_reference,
  get_team,
)


# ---------------------------------------------------------------------------
# get_leagues
# ---------------------------------------------------------------------------
class TestGetLeagues:
  @pytest.mark.parametrize('year', [1947, 1948, 1949])
  def test_baa_only_window(self, year):
    assert get_leagues(year) == [Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA]

  @pytest.mark.parametrize('year', [1968, 1972, 1976])
  def test_aba_coexists_with_nba(self, year):
    assert get_leagues(year) == [
        Leagues.NATIONAL_BASKETBALL_ASSOCIATION,
        Leagues.AMERICAN_BASKETBALL_ASSOCIATION,
    ]

  @pytest.mark.parametrize('year', [1946, 1950, 1967, 1977, 2024])
  def test_nba_only_outside_special_windows(self, year):
    assert get_leagues(year) == [Leagues.NATIONAL_BASKETBALL_ASSOCIATION]


# ---------------------------------------------------------------------------
# data_from_table_name
# ---------------------------------------------------------------------------
class TestDataFromTableName:
  @pytest.mark.parametrize(
      ('table_name', 'expected'),
      [
          ('box-MIA-q1-basic', ('MIA', 'q1', 'basic')),
          ('box-TOR-game-advanced', ('TOR', 'game', 'advanced')),
          ('box-OKC-h2-basic', ('OKC', 'h2', 'basic')),
      ],
  )
  def test_parses_team_period_type(self, table_name, expected):
    assert data_from_table_name(table_name) == expected

  @pytest.mark.parametrize(
      'malformed',
      ['too-short', 'box-MIA-q1', 'a-b-c-d-e', '', 'no_hyphens'],
  )
  def test_rejects_malformed_table_names(self, malformed):
    with pytest.raises(InvalidTableName, match=f'Table name {malformed} is invalid'):
      data_from_table_name(malformed)


# ---------------------------------------------------------------------------
# data_from_file_name
# ---------------------------------------------------------------------------
class TestDataFromFileName:
  def test_parses_league_and_season(self):
    assert data_from_file_name('NBA-2023-10.csv') == ('NBA', '2022-2023')

  def test_season_is_previous_to_year(self):
    league, season = data_from_file_name('BAA-1947-11.csv')
    assert (league, season) == ('BAA', '1946-1947')

  def test_year_must_be_integer(self):
    with pytest.raises(ValueError):
      data_from_file_name('NBA-bogus-10.csv')


# ---------------------------------------------------------------------------
# get_date
# ---------------------------------------------------------------------------
class TestGetDate:
  def test_parses_query_string(self):
    assert get_date('boxscores/?month=11&day=1&year=1991') == pd.Timestamp('1991-11-01')

  def test_returns_pandas_timestamp(self):
    assert isinstance(
        get_date('boxscores/?month=2&day=3&year=2024'), pd.Timestamp
    )

  def test_zero_padding_not_required(self):
    assert get_date('foo/?month=1&day=2&year=2024') == pd.Timestamp('2024-01-02')


# ---------------------------------------------------------------------------
# get_team
# ---------------------------------------------------------------------------
class TestGetTeam:
  @pytest.mark.parametrize(
      ('href', 'expected'),
      [
          ('/teams/MIA/2024.html', 'MIA'),
          ('/teams/BOS/', 'BOS'),
          ('/teams/GSW/players.html', 'GSW'),
      ],
  )
  def test_extracts_team_abbreviation(self, href, expected):
    assert get_team(href) == expected


# ---------------------------------------------------------------------------
# get_reference
# ---------------------------------------------------------------------------
class TestGetReference:
  def test_game_or_team_default(self):
    assert get_reference('/boxscores/202402030ATL.html') == '202402030ATL'

  def test_player_reference_uses_deeper_index(self):
    assert get_reference('/players/a/adebaba01.html', 'player') == 'adebaba01'

  @pytest.mark.parametrize('value', [None, ''])
  def test_none_and_empty_return_none(self, value):
    assert get_reference(value) is None

  def test_coach_reference_uses_same_path_depth_as_player(self):
    # Coaches live at /coaches/<initial>/<id>.html, same depth as players.
    assert get_reference('/coaches/p/popovgr01c.html', 'player') == 'popovgr01c'
