from brws.endpoints.League.Leaders import Leaders
from brws.endpoints.types_ import Leagues
from tests.utils import check_row

def test_leaders():
    leaders = Leaders(Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA, 1947, load=True)
    df = leaders.get_table()
    
    assert len(df) == 20
    
    columns = df.columns
    firs_row = df.iloc[0]
    expected_data = [
        'Points',
        'Joe Fulks',
        'fulksjo01',
        '1389',
    ]
    check_row(firs_row, columns, expected_data)

    leaders = Leaders(Leagues.NATIONAL_BASKETBALL_ASSOCIATION, 2023, load=True)
    df = leaders.get_table()
    
    assert len(df) == 50
    
    columns = df.columns
    firs_row = df.iloc[0]
    expected_data = [
        'Points',
        'Jayson Tatum',
        'tatumja01',
        '2225',
    ]
    check_row(firs_row, columns, expected_data)
