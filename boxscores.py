import requests

from http_service import HTTPService
from errors import InvalidGameReference
from data_types import GameTables


def get_game(table_id, game_reference):
    try:
        http_service = HTTPService()
        data = http_service.game(table_id=table_id, game_reference=game_reference)
    except requests.exceptions.HTTPError as http_error:
        if http_error.response.status_code == requests.codes.not_found:
            raise InvalidGameReference(game_reference=game_reference)
        else:
            raise http_error

    return data


print(get_game(GameTables.FOUR_FACTORS,'202310240DEN'))