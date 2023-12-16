import requests

from utils.common_utils import remove_comments, remove_elements
from utils.team_utils import find_all_tables, find_table as t_find_table
from utils.leagues_utils import  find_table as l_find_table


from constants import TEAM_TABLES_WITH_PLAYOFFS, TEAM_TABLE_NAME_TO_ID, PLAYER_STATS_TABLE_ID_TO_URL
from data_types import Team, Months, LeaguesTables, PlayerStatsTables, StandingsTables

from errors import InvalidTeamAbbrebiation, InvalidTableName, InvalidTableWithPlayoffs, InvalidMonth

class HTTPService:
    BASE_URL = 'https://www.basketball-reference.com'

    def __init__(self):
        pass

    def team_table(self, table_name, team, season_end_year, playoffs):

        if team not in Team:
            raise InvalidTeamAbbrebiation(team)

        if table_name not in TEAM_TABLE_NAME_TO_ID.keys():
            raise InvalidTableName(table_name)
        
        if playoffs and table_name not in TEAM_TABLES_WITH_PLAYOFFS:
            raise InvalidTableWithPlayoffs(table_name)

        url = '{BASE_URL}/teams/{team}/{season_end_year}.html'.format(
            BASE_URL=HTTPService.BASE_URL,
            team=team,
            season_end_year=season_end_year,
        )

        response = requests.get(url=url, allow_redirects=False)
        response.raise_for_status()
        content = remove_comments(response.content)

        df_table = t_find_table(content, table_name, playoffs)        

        return df_table
    
    def team_data(self, team, season_end_year, playoffs):
        
        if team not in Team:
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
    
    def schedule(self, season_end_year, month):
        
        if month not in Months:
            raise InvalidMonth(month)

        url = '{BASE_URL}/leagues/NBA_{season_end_year}_games-{month}.html'.format(
            BASE_URL=HTTPService.BASE_URL,
            season_end_year=season_end_year,
            month=month,
        )

        response = requests.get(url=url, allow_redirects=False)
        response.raise_for_status()
        content = remove_comments(response.content)

        table_id = LeaguesTables.SCHEDULE
        df_table = l_find_table(content, table_id)

        return df_table

    def index(self):

        url = '{BASE_URL}/leagues/'.format(
            BASE_URL=HTTPService.BASE_URL,
        )

        response = requests.get(url=url, allow_redirects=False)
        response.raise_for_status()
        content = remove_comments(response.content)

        table_id = LeaguesTables.INDEX
        df_table = l_find_table(content,table_id)

        return df_table

    def player_stats(self, table_id, season_end_year):
        if table_id not in PlayerStatsTables or table_id not in PLAYER_STATS_TABLE_ID_TO_URL.keys():
            raise InvalidTableName(table_id)
        
        table_url = PLAYER_STATS_TABLE_ID_TO_URL[table_id]
        
        url = '{BASE_URL}/leagues/NBA_{season_end_year}_{table_url}.html'.format(
            BASE_URL=HTTPService.BASE_URL,
            season_end_year=season_end_year,
            table_url=table_url,
        )

        response = requests.get(url=url, allow_redirects=False)
        response.raise_for_status()
        content = remove_comments(response.content)

        df_table = l_find_table(content,table_id)

        return df_table
    
    def coaches(self, season_end_year):
        
        url = '{BASE_URL}/leagues/NBA_{season_end_year}_coaches.html'.format(
            BASE_URL=HTTPService.BASE_URL,
            season_end_year=season_end_year,
        )

        response = requests.get(url=url, allow_redirects=False)
        response.raise_for_status()
        content = remove_comments(response.content)

        table_id = LeaguesTables.COACHES
        df_table = l_find_table(content,table_id)

        return df_table
    
    def standings(self, table_id, season_end_year):
        if table_id not in StandingsTables:
            raise InvalidTableName(table_id)
         
        url = '{BASE_URL}/leagues/NBA_{season_end_year}_standings.html'.format(
            BASE_URL=HTTPService.BASE_URL,
            season_end_year=season_end_year,
        )

        response = requests.get(url=url, allow_redirects=False)
        response.raise_for_status()
        content = remove_comments(response.content)

        df_table = l_find_table(content,table_id)

        return df_table