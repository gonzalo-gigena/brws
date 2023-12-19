import requests

from utils.http_service import HTTPService
from errors import InvalidSeason
from data_types import Team, TeamTables

def get(team, season_end_year):
    try:
        http_service = HTTPService()
        data = http_service.team_data(team=team, season_end_year=season_end_year)
    except requests.exceptions.HTTPError as http_error:
        if http_error.response.status_code == requests.codes.not_found:
            raise InvalidSeason(season_end_year=season_end_year)
        else:
            raise http_error

    return data


df = get(Team.LOS_ANGELES_LAKERS, 2023)
print(df)