import requests

from utils.http_service import HTTPService
from errors import InvalidGameReference
from data_types import GameTables, PeriodType, Location


def get_game(game_reference):
    try:
        http_service = HTTPService()
        data = http_service.game(game_reference=game_reference)
    except requests.exceptions.HTTPError as http_error:
        if http_error.response.status_code == requests.codes.not_found:
            raise InvalidGameReference(game_reference=game_reference)
        else:
            print(http_error.response.headers)
            raise http_error

    return data

print(get_game('202310240DEN'))
