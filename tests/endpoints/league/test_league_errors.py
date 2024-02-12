from brws.endpoints.League.Leaders import Leaders
from brws.endpoints.League.Coaches import Coaches
from brws.endpoints.League.LeagueStandings import Standings
from brws.endpoints.types_ import Leagues, StandingsTables
from brws.library.errors import InvalidLeague, InvalidTableName

def test_game_stats():
    league = Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA
    year = 2023
    try:
        leaders = Leaders(league, year, load=True) # Invalid league
        assert False, 'Exception not raised'
    except InvalidLeague as e:
        message = 'League BAA is invalid'
        assert str(e) == message

def test_game_coaches():
    league = Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA
    year = 2023
    try:
        coaches = Coaches(league, year, load=True) # Invalid league
        assert False, 'Exception not raised'
    except InvalidLeague as e:
        message = 'League BAA is invalid'
        assert str(e) == message

def test_standings():
    league = Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA
    year = 2023
    try:
        standings = Standings(league, year, load=True) # Invalid league
        assert False, 'Exception not raised'
    except InvalidLeague as e:
        message = 'League BAA is invalid'
        assert str(e) == message

    try:
        standings = Standings(Leagues.NATIONAL_BASKETBALL_ASSOCIATION, 2023, load=True)
        table = standings.get_table(StandingsTables.DIVISION)
        assert False, 'Exception not raised'
    except InvalidTableName as e:
        message = f'Table name {StandingsTables.DIVISION} is invalid'
        assert str(e) == message
    
    try:
        standings = Standings(Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA, 1947, load=True)
        table = standings.get_table(StandingsTables.EASTERN_CONFERENCE)
    except InvalidTableName as e:
        message = f'Table name {StandingsTables.EASTERN_CONFERENCE} is invalid'
        assert str(e) == message

def test_player_stats_totals():
    pass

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
