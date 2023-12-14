import requests
import re

from utils import find_all_tables, find_table, remove_comments
from team_constants import TABLE_NAME_TO_ID, TABLES_WITH_PLAYOFFS
from data_types import TEAM_ABBREVIATIONS_TO_TEAM

from errors import InvalidTeamAbbrebiation, InvalidTableName, InvalidTableWithPlayoffs

class HTTPService:
    BASE_URL = 'https://www.basketball-reference.com'

    def __init__(self):
        pass

    def team_table(self, table_name, team, season_end_year, playoffs):

        if team not in TEAM_ABBREVIATIONS_TO_TEAM.keys():
            raise InvalidTeamAbbrebiation(team)

        if table_name not in TABLE_NAME_TO_ID.keys():
            raise InvalidTableName(table_name)
        
        if playoffs and table_name not in TABLES_WITH_PLAYOFFS:
            raise InvalidTableWithPlayoffs(table_name)

        url = '{BASE_URL}/teams/{team}/{season_end_year}.html'.format(
            BASE_URL=HTTPService.BASE_URL,
            team=team,
            season_end_year=season_end_year,
        )

        response = requests.get(url=url, allow_redirects=False)
        response.raise_for_status()
        content = remove_comments(response.content)

        df_table = find_table(content, table_name, playoffs)        

        return df_table
    
    def team_data(self, team, season_end_year, playoffs):
        
        if team not in TEAM_ABBREVIATIONS_TO_TEAM.keys():
            raise InvalidTeamAbbrebiation(team)

        url = '{BASE_URL}/teams/{team}/{season_end_year}.html'.format(
            BASE_URL=HTTPService.BASE_URL,
            team=team,
            season_end_year=season_end_year,
        )

        response = requests.get(url=url, allow_redirects=False)
        response.raise_for_status()
        content = remove_comments(response.content)

        data = find_all_tables(content, team, playoffs)

        return data
    