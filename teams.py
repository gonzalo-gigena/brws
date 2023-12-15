import requests

from http_service import HTTPService
from errors import InvalidSeason
from team_constants import TABLE_NAME_TO_ID
from data_types import Team


def get_table(table_name, team , season_end_year, playoffs=False):
    try:
        http_service = HTTPService()
        data = http_service.team_table(table_name=table_name, team=team, season_end_year=season_end_year, playoffs=playoffs)
    except requests.exceptions.HTTPError as http_error:
        if http_error.response.status_code == requests.codes.not_found:
            raise InvalidSeason(season_end_year=season_end_year)
        else:
            raise http_error

    return data

def get_all(team, season_end_year, playoffs=False):
    try:
        http_service = HTTPService()
        data = http_service.team_data(team=team, season_end_year=season_end_year,playoffs=playoffs)
    except requests.exceptions.HTTPError as http_error:
        if http_error.response.status_code == requests.codes.not_found:
            raise InvalidSeason(season_end_year=season_end_year)
        else:
            raise http_error

    return data

print(get_all(Team.LOS_ANGELES_LAKERS,2023, playoffs=True))


#for table_name in TABLE_NAME_TO_ID.keys():
#    df = get_table(table_name,'LAL', 2024)
#    print(df)
