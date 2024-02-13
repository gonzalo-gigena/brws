import requests
from brws.endpoints.League.Leaders import Leaders
from brws.endpoints.League.Coaches import Coaches
from brws.endpoints.League.LeagueStandings import Standings
from brws.endpoints.League.PlayerStats import PlayerStats
from brws.endpoints.types_ import Leagues, StandingsTables, PlayerStatsTables
from brws.library.errors import InvalidLeague, InvalidTableName

def test_game_stats_invalid_league():
    try:
        leaders = Leaders(Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA, 2023, load=True) # Invalid league
        assert False, 'Exception not raised'
    except InvalidLeague as e:
        message = 'League BAA is invalid'
        assert str(e) == message

def test_game_coaches_invalid_league():
    try:
        coaches = Coaches(Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA, 2023, load=True) # Invalid league
        assert False, 'Exception not raised'
    except InvalidLeague as e:
        message = 'League BAA is invalid'
        assert str(e) == message

def test_standings_invalid_league():
    try:
        standings = Standings(Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA, 2023, load=True) # Invalid league
        assert False, 'Exception not raised'
    except InvalidLeague as e:
        message = 'League BAA is invalid'
        assert str(e) == message

def test_standings_invalid_division():
    try:
        standings = Standings(Leagues.NATIONAL_BASKETBALL_ASSOCIATION, 2023, load=True)
        table = standings.get_table(StandingsTables.DIVISION)
        assert False, 'Exception not raised'
    except InvalidTableName as e:
        message = f'Table name {StandingsTables.DIVISION} is invalid'
        assert str(e) == message

def test_standings_invalid_table():
    try:
        standings = Standings(Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA, 1947, load=True)
        table = standings.get_table(StandingsTables.EASTERN_CONFERENCE)
    except InvalidTableName as e:
        message = f'Table name {StandingsTables.EASTERN_CONFERENCE} is invalid'
        assert str(e) == message

def test_player_stats_invalid_league():
    try:
        table = PlayerStatsTables.ADVANCED
        playerStats = PlayerStats(Leagues.NATIONAL_BASKETBALL_ASSOCIATION, 1947, table, load=True) # Invalid league
    except InvalidLeague as e:
        message = 'League NBA is invalid'
        assert str(e) == message

def test_player_stats_invalid_table():
    try:
        table = PlayerStatsTables.PER_100_POSS
        playerStats = PlayerStats(Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA, 1947, table, load=True)
        table = playerStats.get_table()
    except requests.exceptions.HTTPError as e:
        endpoint = f'leagues/NBA_1947_per_poss.html'
        message = '404 Client Error: Not Found for url: https://www.basketball-reference.com/'+endpoint
        assert str(e) == message

def test_player_stats_per_game():
    pass

def test_player_stats_per36_minute():
    pass

def test_player_stats_per_100_poss():
    pass

def test_player_stats_pbp():
    pass

def test_player_stats_shootting():
    pass

def test_player_stats_adj_shooting():
    pass

def schedule_by_month():
    pass
