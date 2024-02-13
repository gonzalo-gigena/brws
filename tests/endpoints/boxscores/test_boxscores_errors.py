from brws.endpoints.Boxscores.Stats import Stats
from brws.endpoints.Boxscores.ByDate import ByDate
import requests

def test_game_stats():
    try:
        game_reference = '1234' # Invalid Game reference
        game = Stats(game_reference, load=True)
        assert False, 'Exception not raised'
    except requests.exceptions.HTTPError as e:
        message = '404 Client Error: Not Found for url: https://www.basketball-reference.com/boxscores/1234.html'
        assert str(e) == message


def test_by_date():
    try:
        bydate = ByDate(20, 20, 2024, load=True) #Invalid date
        assert False, 'Exception not raised'
    except ValueError as e:
        message = 'month must be in 1..12: 2024-20-20 present at position 0'
        assert str(e) == message
    
def test_play_by_play():
    pass

def test_play_by_play_old():
    pass

def test_shot_chart():
    pass

def test_shot_chart_old():
    pass

def test_plus_minus():
    pass

def test_plus_minus_old():
    pass
