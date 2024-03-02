import pandas as pd
import requests

from action_utils import PATH, SEASON_END_YEAR, SEASON, LEAGUE
from brws.endpoints.League.PlayerStats import PlayerStats
from brws.endpoints.types_ import PlayerStatsTables

def get_stats(season_end_year):
    for table_id in PlayerStatsTables:
        df = pd.read_csv(f'{PATH}/player_stats/{table_id}.csv')
        df = df[df['Season'] != SEASON]
        
        print(LEAGUE, season_end_year, table_id)
        try:
            player_stats = PlayerStats(LEAGUE, season_end_year, table_id, load=True)

            table = player_stats.get_table()
            table['Season'] = SEASON
            table['League'] = LEAGUE

            df = pd.concat([table, df], ignore_index=True)
        except requests.HTTPError as e:
            print(e)

        df.to_csv(f'{PATH}/player_stats/{table_id}.csv',index=False)


if __name__ == '__main__':
    get_stats(SEASON_END_YEAR)
