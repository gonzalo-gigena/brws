from brws.endpoints.Boxscores.Stats import GameStats


def test_game_stats():
    game_reference = '202401170TOR'
    game = GameStats(game_reference, load=True, rewrite=True)
    assert game.get_scores() == ['24-17', '16-25']
    
    tables = game.get_tables()
    expected_tables = [
        'box-MIA-game-basic', 'box-TOR-game-basic', 'box-MIA-game-advanced', 'box-TOR-game-advanced', 'box-MIA-q1-basic', 'box-TOR-q1-basic', 'box-MIA-q2-basic', 'box-TOR-q2-basic', 'box-MIA-h1-basic', 'box-TOR-h1-basic', 'box-MIA-q3-basic', 'box-TOR-q3-basic', 'box-MIA-q4-basic', 'box-TOR-q4-basic', 'box-MIA-h2-basic', 'box-TOR-h2-basic'
    ]
    assert len(tables) == len(expected_tables)
    
    for table in tables:
        assert table in expected_tables