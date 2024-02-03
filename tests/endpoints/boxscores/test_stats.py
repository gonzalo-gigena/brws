from brws.endpoints.Boxscores.Stats import GameStats

def check_row(df, columns, expected):
    assert len(columns) == len(expected)
    for i in range(len(columns)):
        assert df[columns[i]][0] == expected[i]

def check_tables(tables, expected):
    assert len(tables) == len(expected)

    for table in tables:
        assert table in expected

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
    check_row(Adebayo, columns, expected_data)
