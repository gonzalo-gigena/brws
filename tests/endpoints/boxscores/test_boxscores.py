from brws.endpoints.Boxscores.Stats import GameStats
from brws.endpoints.Boxscores.ByDate import ByDate
from tests.utils import check_row, check_row_tuples, check_tables

def test_game_stats():
    game_reference = '202401170TOR'
    game = GameStats(game_reference, load=True)
    scores = game.get_table('scores')
    assert scores == ['24-17', '16-25']

    tables = game.get_tables()
    expected_tables = [
        'line_score',
        'four_factors',
        'box-MIA-game-basic',
        'box-TOR-game-basic',
        'box-MIA-game-advanced',
        'box-TOR-game-advanced',
        'box-MIA-q1-basic',
        'box-TOR-q1-basic',
        'box-MIA-q2-basic',
        'box-TOR-q2-basic',
        'box-MIA-h1-basic',
        'box-TOR-h1-basic',
        'box-MIA-q3-basic',
        'box-TOR-q3-basic',
        'box-MIA-q4-basic',
        'box-TOR-q4-basic',
        'box-MIA-h2-basic',
        'box-TOR-h2-basic',
        'filters',
        'scores'
    ]
    check_tables(tables, expected_tables)

    basic = game.get_table('box-MIA-game-basic')
    columns = basic.columns
    expected_data = [
        'Bam Adebayo',
        '35:49',
        '7',
        '13',
        '.538',
        '0',
        '0',
        '',
        '2',
        '3',
        '.667',
        '1',
        '4',
        '5',
        '4',
        '1',
        '0',
        '2',
        '3',
        '16',
        '-23'
    ]

    Adebayo = basic.iloc[0]
    check_row_tuples(Adebayo, columns, expected_data)

def test_by_date():
    bydate = ByDate(3, 2, 2024, load=True)
    df = bydate.get_table()
    
    assert len(df) == 6
    
    columns = df.columns
    firs_row = df.iloc[0]
    expected_data = [
        'GSW',
        '134',
        'ATL',
        '141',
        '202402030ATL',
        'OT'
    ]
    check_row(firs_row, columns, expected_data)
    
    second_row = df.iloc[1]
    expected_data = [
        'SAC',
        '123',
        'CHI',
        '115',
        '202402030CHI',
        None
    ]
    check_row(second_row, columns, expected_data)