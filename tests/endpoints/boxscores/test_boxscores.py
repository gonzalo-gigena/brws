from brws.endpoints.Boxscores.ShotChart import ShotChart
from brws.endpoints.Boxscores.Stats import Stats
from brws.endpoints.Boxscores.ByDate import ByDate
from tests.utils import check_row, check_row_tuples, check_tables

def test_game_stats():
    game_reference = '202401170TOR'
    game = Stats(game_reference, load=True)
    scores = game.get_table('scores')
    assert scores == ['24-17', '16-25']

    filters = game.get_table('filters')
    assert filters == ['box-score', 'play-by-play', 'shot-charts', 'plus/minus']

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

def test_game_stats_play_in():
    game_reference = '202304140MIN'
    game = Stats(game_reference, load=True)
    scores = game.get_table('scores')
    assert scores == [None, None]

    filters = game.get_table('filters')
    assert filters == ['box-score', 'play-by-play', 'shot-charts', 'plus/minus']

    tables = game.get_tables()
    expected_tables = [
        'line_score',
        'four_factors',
        'box-OKC-game-basic',
        'box-MIN-game-basic',
        'box-OKC-game-advanced',
        'box-MIN-game-advanced',
        'box-OKC-q1-basic',
        'box-MIN-q1-basic',
        'box-OKC-q2-basic',
        'box-MIN-q2-basic',
        'box-OKC-h1-basic',
        'box-MIN-h1-basic',
        'box-OKC-q3-basic',
        'box-MIN-q3-basic',
        'box-OKC-q4-basic',
        'box-MIN-q4-basic',
        'box-OKC-h2-basic',
        'box-MIN-h2-basic',
        'filters',
        'scores'
    ]
    check_tables(tables, expected_tables)

    basic = game.get_table('box-OKC-game-basic')
    columns = basic.columns
    expected_data = [
        'Luguentz Dort',
        '36:15',
        '6',
        '14',
        '.429',
        '4',
        '8',
        '.500',
        '1',
        '2',
        '.500',
        '2',
        '6',
        '8',
        '3',
        '2',
        '0',
        '1',
        '3',
        '17',
        '-14'
    ]

    Luguentz = basic.iloc[0]
    check_row_tuples(Luguentz, columns, expected_data)

def test_game_stats_old():
    game_reference = '194611030CLR'
    game = Stats(game_reference, load=True)
    scores = game.get_table('scores')
    assert scores == ['0-2', '1-0']

    scores = game.get_table('filters')
    assert scores == []

    tables = game.get_tables()
    expected_tables = [
        'line_score',
        'box-TRH-game-basic',
        'box-CLR-game-basic',
        'filters',
        'scores'
    ]

    check_tables(tables, expected_tables)
    basic = game.get_table('box-TRH-game-basic')
    columns = basic.columns
    expected_data = [
        'George Nostrand',
        '',
        '7',
        '',
        '',
        '3',
        '5',
        '.600',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '3',
        '17'
    ]
    George = basic.iloc[0]
    check_row_tuples(George, columns, expected_data)

    basic = game.get_table('box-CLR-game-basic')
    columns = basic.columns
    expected_data = [
        'Frankie Baumholtz',
        '',
        '10',
        '',
        '',
        '5',
        '7',
        '.714',
        '',
        '',
        '',
        '',
        '',
        '',
        '',
        '3',
        '25'
    ]
    Frankie = basic.iloc[0]
    check_row_tuples(Frankie, columns, expected_data)

def test_by_date():
    bydate = ByDate(3, 2, 2024, load=True)
    df = bydate.get_table()

    assert len(df) == 6

    columns = df.columns
    first_row = df.iloc[0]
    expected_data = [
        'GSW',
        '134',
        'ATL',
        '141',
        '202402030ATL',
        'OT'
    ]
    check_row(first_row, columns, expected_data)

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

def test_by_date_old():
    bydate = ByDate(9, 2, 1947, load=True)
    df = bydate.get_table()

    assert len(df) == 2
    print(df)
    columns = df.columns
    first_row = df.iloc[0]
    expected_data = [
        'WSC',
        '67',
        'CHS',
        '85',
        '194702090CHS',
        None
    ]
    check_row(first_row, columns, expected_data)

    second_row = df.iloc[1]
    expected_data = [
        'DTF',
        '74',
        'CLR',
        '69',
        '194702090CLR',
        None
    ]
    check_row(second_row, columns, expected_data)

def test_by_date_empty():
    bydate = ByDate(10, 10, 1910, load=True)
    df = bydate.get_table()

    assert len(df) == 0
    print(df)

def test_play_by_play():
    pass

def test_play_by_play_old():
    pass

def test_shot_chart():
    shotChart = ShotChart('202402040OKC', load=True)

    tables = shotChart.get_tables()
    expected_tables = ['OKC', 'TOR']
    check_tables(tables, expected_tables)

    df_okc = shotChart.get_table('OKC')
    assert len(df_okc) == 110

    first_row = df_okc.iloc[0]
    columns = df_okc.columns
    expected_data = [
        'OKC',
        'Luguentz Dort',
        'dortlu01',
        238,
        103,
        'q1',
        '11:43',
        'miss',
        '25',
        '3',
        '0-0'
    ]

    check_row(first_row, columns, expected_data)

def test_plus_minus():
    pass

def test_plus_minus_old():
    pass
