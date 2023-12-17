import requests
from utils.boxscores_utils import find_boxscores

from utils.common_utils import remove_comments, find_table
from utils.team_utils import find_all_tables

from constants import PLAYER_STATS_TABLE_ID_TO_URL
from data_types import Team, Months, LeaguesTables, PlayerStatsTables, StandingsTables, TeamTables, GameTables, PeriodType

from errors import InvalidTeamAbbrebiation, InvalidTableName, InvalidMonth, InvalidPeriodType, TableHasNoPeriodOrLocation

class HTTPService:
    BASE_URL = 'https://www.basketball-reference.com'

    def __init__(self):
        pass

    def team_table(self, table_id, team, season_end_year):

        if team not in Team:
            raise InvalidTeamAbbrebiation(team)

        if table_id not in TeamTables:
            raise InvalidTableName(table_id)

        url = '{BASE_URL}/teams/{team}/{season_end_year}.html'.format(
            BASE_URL=HTTPService.BASE_URL,
            team=team,
            season_end_year=season_end_year,
        )

        response = requests.get(url=url, allow_redirects=False)
        response.raise_for_status()
        content = remove_comments(response.content)

        df_table = find_table(content, table_id)        

        return df_table
    
    def team_data(self, team, season_end_year):
        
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

        data = find_all_tables(content)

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
        df_table = find_table(content, table_id)

        return df_table

    def index(self):

        url = '{BASE_URL}/leagues/'.format(
            BASE_URL=HTTPService.BASE_URL,
        )

        response = requests.get(url=url, allow_redirects=False)
        response.raise_for_status()
        content = remove_comments(response.content)

        table_id = LeaguesTables.INDEX
        df_table = find_table(content,table_id)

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

        df_table = find_table(content,table_id)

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
        df_table = find_table(content,table_id)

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

        df_table = find_table(content,table_id)

        return df_table
    
    def game(self,table_id, game_reference, period_type, location):

        if table_id in [GameTables.FOUR_FACTORS, GameTables.LINE_SCORE] and (period_type or location):
            raise TableHasNoPeriodOrLocation(table_id)

        if table_id not in GameTables:
            raise InvalidTableName(table_id)
        
        if period_type and period_type != PeriodType.GAME and table_id == GameTables.ADVANCED:
            raise InvalidPeriodType(period_type)
         
        url = '{BASE_URL}/boxscores/{game_reference}.html'.format(
            BASE_URL=HTTPService.BASE_URL,
            game_reference=game_reference,
        )
        
        response = requests.get(url=url, allow_redirects=False)
        response.raise_for_status()
        content = remove_comments(response.content)

        if table_id in [GameTables.ADVANCED, GameTables.BASIC]:
            df_table = find_boxscores(content, table_id, location, period_type)
        else:
            df_table = find_table(content,table_id)

        return df_table