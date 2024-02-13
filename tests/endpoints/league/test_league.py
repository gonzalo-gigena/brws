from brws.endpoints.League.Leaders import Leaders
from brws.endpoints.League.Coaches import Coaches
from brws.endpoints.League.Index import Index
from brws.endpoints.League.LeagueStandings import Standings
from brws.endpoints.League.PlayerStats import PlayerStats
from brws.endpoints.League.ScheduleByMonth import ScheduleByMonth
from brws.endpoints.types_ import Leagues, StandingsTables
from brws.library.constants import COACHES_COL, INDEX_COL
from tests.utils import check_row, check_columns, check_tables, check_row_with_nan

def test_leaders():
    leaders = Leaders(Leagues.NATIONAL_BASKETBALL_ASSOCIATION, 2023, load=True)
    df = leaders.get_table()

    assert len(df) == 50

    columns = df.columns
    first_row = df.iloc[0]
    expected_data = [
        'Points',
        'Jayson Tatum',
        'tatumja01',
        '2225',
    ]
    check_row(first_row, columns, expected_data)

def test_leaders_old():
    leaders = Leaders(Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA, 1947, load=True)
    df = leaders.get_table()

    assert len(df) == 20

    columns = df.columns
    first_row = df.iloc[0]
    expected_data = [
        'Points',
        'Joe Fulks',
        'fulksjo01',
        '1389',
    ]
    check_row(first_row, columns, expected_data)

def test_coaches():
    coaches = Coaches(Leagues.NATIONAL_BASKETBALL_ASSOCIATION, 2023, load=True)
    df = coaches.get_table()

    columns = df.columns
    expected_columns = list(filter(lambda x: len(x), COACHES_COL + ['Coach Reference']))
    check_columns(columns, expected_columns)

    first_row = df.iloc[0]
    expected_data = [
        'Nate McMillan',
        'ATL',
        '3',
        '19',
        '59',
        '29',
        '30',
        '179',
        '99',
        '80',
        '1428',
        '760',
        '668',
        '.532',
        '',
        '',
        '',
        '23',
        '11',
        '12',
        '76',
        '28',
        '48',
        'mcmilna01c'
    ]
    check_row(first_row, columns, expected_data)

def test_coaches_old():
    coaches = Coaches(Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA, 1947, load=True)
    df = coaches.get_table()

    columns = df.columns
    expected_columns = list(filter(lambda x: len(x), COACHES_COL + ['Coach Reference']))
    check_columns(columns, expected_columns)

    first_row = df.iloc[0]
    expected_data = [
        'John Russell',
        'BOS',
        '1',
        '1',
        '60',
        '22',
        '38',
        '60',
        '22',
        '38',
        '60',
        '22',
        '38',
        '.367',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        'russejo99c'
    ]
    check_row(first_row, columns, expected_data)

def test_index():
    index = Index(load=True)
    df = index.get_table()

    expected_columns = INDEX_COL
    columns = df.columns
    check_columns(columns, expected_columns)

    season_22_23 = df.iloc[1]

    expected_data = [
        '2022-23',
        'NBA',
        'Denver Nuggets',
        'J. Embiid',
        'P. Banchero',
        'J. Tatum (2225)',
        'D. Sabonis (973)',
        'T. Young (741)',
        'N. Jokić (14.9)'
    ]
    check_row(season_22_23, columns, expected_data)

def test_standings():
    standings = Standings(Leagues.NATIONAL_BASKETBALL_ASSOCIATION, 2023, load=True)
    tables = standings.get_tables()
    expected_tables = [
        StandingsTables.EASTERN_DIVISION.value,
        StandingsTables.WESTERN_DIVISION.value,
        StandingsTables.EASTERN_CONFERENCE.value,
        StandingsTables.WESTERN_CONFERENCE.value,
        StandingsTables.EXPANDED_STANDINGS.value,
        StandingsTables.TEAM_VS_TEAM.value
    ]
    check_tables(tables, expected_tables)

def test_standings_eastern():
    standings = Standings(Leagues.NATIONAL_BASKETBALL_ASSOCIATION, 2023, load=True)
    eastern_conference = standings.get_table(StandingsTables.EASTERN_CONFERENCE)
    assert len(eastern_conference) == 15

    columns = eastern_conference.columns
    expected_columns_e = [
        'Eastern Conference',
        'W',
        'L',
        'W/L%',
        'GB',
        'PS/G',
        'PA/G',
        'SRS'
    ]
    check_columns(columns, expected_columns_e)

    first_row = eastern_conference.iloc[0]
    expected_data = [
        'Milwaukee Bucks*',
        58,
        24,
        0.707,
        '—',
        116.9,
        113.3,
        3.61
    ]
    check_row(first_row, columns, expected_data)

    eastern_division = standings.get_table(StandingsTables.EASTERN_DIVISION)
    check_columns(columns, expected_columns_e)
    assert len(eastern_division) == 15

def test_standings_western():
    standings = Standings(Leagues.NATIONAL_BASKETBALL_ASSOCIATION, 2023, load=True)
    western_conference = standings.get_table(StandingsTables.WESTERN_CONFERENCE)
    assert len(western_conference) == 15

    columns = western_conference.columns
    expected_columns_w = [
        'Western Conference',
        'W',
        'L',
        'W/L%',
        'GB',
        'PS/G',
        'PA/G',
        'SRS'
    ]
    check_columns(western_conference.columns, expected_columns_w)

    first_row = western_conference.iloc[0]
    expected_data = [
        'Denver Nuggets*',
        53,
        29,
        .646,
        '—',
        115.8,
        112.5,
        3.04,
    ]
    check_row(first_row, columns, expected_data)


    western_division = standings.get_table(StandingsTables.WESTERN_DIVISION)
    check_columns(columns, expected_columns_w)
    assert len(western_division) == 15

def test_standings_tvt():
    standings = Standings(Leagues.NATIONAL_BASKETBALL_ASSOCIATION, 2023, load=True)
    tvt = standings.get_table(StandingsTables.TEAM_VS_TEAM)
    assert len(tvt) == 30

    columns = tvt.columns
    first_row = tvt.iloc[0]
    expected_data = [
        'Atlanta Hawks',
        float('NaN'),
        '0-3',
        '1-3',
        '2-2',
        '1-3',
        '2-1',
        '2-0',
        '1-1',
        '4-0',
        '1-1',
        '1-1',
        '2-1',
        '1-1',
        '0-2',
        '0-2',
        '1-3',
        '2-2',
        '0-2',
        '1-1',
        '2-2',
        '1-1',
        '3-1',
        '1-3',
        '2-0',
        '1-1',
        '2-0',
        '1-1',
        '2-1',
        '1-1',
        '3-1'
    ]
    check_row_with_nan(first_row, columns, expected_data, [1])

def test_standings_expanded():
    standings = Standings(Leagues.NATIONAL_BASKETBALL_ASSOCIATION, 2023, load=True)
    expanded = standings.get_table(StandingsTables.EXPANDED_STANDINGS)
    assert len(expanded) == 30

    columns = expanded.columns
    first_row = expanded.iloc[0]
    expected_data = [
        'Milwaukee Bucks',
        '58-24',
        '32-9',
        '26-15',
        '35-17',
        '23-7',
        '12-6',
        '11-5',
        '12-6',
        '9-1',
        '8-2',
        '6-4',
        '41-17',
        '17-7',
        '6-1',
        '30-15',
        '6-0',
        '9-5',
        '8-7',
        '11-5',
        '10-0',
        '11-5',
        '3-2'
    ]
    check_row(first_row, columns, expected_data)


def test_standings_old():
    standings = Standings(Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA, 1947, load=True)
    tables = standings.get_tables()
    expected_tables = [
        StandingsTables.DIVISION.value,
        StandingsTables.EXPANDED_STANDINGS.value,
        StandingsTables.TEAM_VS_TEAM.value
    ]
    check_tables(tables, expected_tables)

def test_standings_old_division():
    standings = Standings(Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA, 1947, load=True)
    division = standings.get_table(StandingsTables.DIVISION)
    assert len(division) == 11

    columns = division.columns
    first_row = division.iloc[0]
    expected_data = [
        'Washington Capitols*',
        49,
        11,
        .817,
        '—',
        73.8,
        63.9,
        8.99,
    ]
    check_row(first_row, columns, expected_data)

def test_standings_old_tvt():
    standings = Standings(Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA, 1947, load=True)
    tvt = standings.get_table(StandingsTables.TEAM_VS_TEAM)
    assert len(tvt) == 11

    columns = tvt.columns
    first_row = tvt.iloc[0]
    expected_data = [
        'Boston Celtics',
        float('NaN'),
        '0-6',
        '2-4',
        '3-3',
        '4-2',
        '1-5',
        '5-1',
        '1-5',
        '1-5',
        '4-2',
        '1-5'
    ]
    check_row_with_nan(first_row, columns, expected_data, [1])

def test_standings_old_expanded():
    standings = Standings(Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA, 1947, load=True)
    expanded = standings.get_table(StandingsTables.EXPANDED_STANDINGS)
    assert len(expanded) == 11

    columns = expanded.columns
    first_row = expanded.iloc[0]
    expected_data = [
        'Washington Capitols',
        '49-11',
        '29-1',
        '20-10',
        '25-5',
        '24-6',
        '7-2',
        '35-2',
        '9-3',
        '10-0',
        '10-4',
        '10-3',
        '10-1',
    ]
    check_row(first_row, columns, expected_data)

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
