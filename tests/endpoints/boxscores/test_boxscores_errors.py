import requests

from brws.endpoints.types_ import Team
from brws.endpoints.Boxscores.Stats import Stats
from brws.endpoints.Boxscores.ByDate import ByDate
from brws.endpoints.Boxscores.ShotChart import ShotChart
from brws.library.errors import InvalidTableName

def test_game_stats():
    try:
        game_reference = '1234' # Invalid Game reference
        Stats(game_reference, load=True)
        assert False, 'Exception not raised'
    except requests.exceptions.HTTPError as e:
        message = '404 Client Error: Not Found for url: https://www.basketball-reference.com/boxscores/1234.html'
        assert str(e) == message


def test_by_date():
    try:
        ByDate(20, 20, 2024, load=True) #Invalid date
        assert False, 'Exception not raised'
    except ValueError as e:
        message = 'month must be in 1..12: 2024-20-20 present at position 0'
        assert str(e) == message

def test_play_by_play():
    pass

def test_play_by_play_old():
    pass

def test_shot_chart():
    try:
        # Older games don't have shot charts
        ShotChart('194611080TRH', load=True)
        assert False, 'Exception not raised'
    except requests.exceptions.HTTPError as e:
        message = '404 Client Error: Not Found for url: '+ \
            'https://www.basketball-reference.com/boxscores/shot-chart/194611080TRH.html'
        assert str(e) == message

    try:
        shotChart = ShotChart('202402040OKC', load=True)
        shotChart.get_table(Team.DENVER_NUGGETS)
    except InvalidTableName as e:
        message = f'Table name {Team.DENVER_NUGGETS} is invalid'
        assert str(e) == message

def test_plus_minus():
    pass

def test_plus_minus_old():
    pass