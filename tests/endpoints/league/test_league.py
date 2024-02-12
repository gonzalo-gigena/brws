from brws.endpoints.League.Leaders import Leaders
from brws.endpoints.League.Coaches import Coaches
from brws.endpoints.League.Index import Index
from brws.endpoints.League.LeagueStandings import Standings
from brws.endpoints.League.PlayerStats import PlayerStats
from brws.endpoints.League.ScheduleByMonth import ScheduleByMonth
from brws.endpoints.types_ import Leagues
from brws.library.constants import COACHES_COL, INDEX_COL
from tests.utils import check_row, check_columns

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
    