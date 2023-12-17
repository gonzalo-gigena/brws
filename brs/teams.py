import requests

from http_service import HTTPService
from errors import InvalidSeason
from data_types import Team, TeamTables


def get_table(table_id, team , season_end_year, playoffs=False):
    try:
        http_service = HTTPService()
        data = http_service.team_table(table_id=table_id, team=team, season_end_year=season_end_year, playoffs=playoffs)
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

#print(get_all(Team.LOS_ANGELES_LAKERS, 2023))
#for table_id in TeamTables:
#    df = get_table(table_id,Team.LOS_ANGELES_LAKERS, 2023)
#    print(df)

#print(get_table(TeamTables.TEAM_MISC,Team.LOS_ANGELES_LAKERS, 2023))