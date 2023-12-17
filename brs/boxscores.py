import requests

from http_service import HTTPService
from errors import InvalidGameReference
from data_types import GameTables, PeriodType, Location


def get_game(table_id, game_reference, period_type = None, location = None):
    try:
        http_service = HTTPService()
        data = http_service.game(
            table_id=table_id,
            game_reference=game_reference,
            period_type=period_type,
            location= location
        )
    except requests.exceptions.HTTPError as http_error:
        if http_error.response.status_code == requests.codes.not_found:
            raise InvalidGameReference(game_reference=game_reference)
        else:
            print(http_error.response.headers)
            raise http_error

    return data

print(get_game(GameTables.BASIC,'202310240DEN', PeriodType.Q1, Location.HOME))
print(get_game(GameTables.ADVANCED,'202310240DEN', PeriodType.Q1, Location.HOME))
print(get_game(GameTables.FOUR_FACTORS,'202310240DEN'))
print(get_game(GameTables.LINE_SCORE,'202310240DEN'))