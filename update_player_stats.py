import pandas as pd
from brws.endpoints.League.PlayerStats import PlayerStats
from brws.endpoints.types_ import PlayerStatsTables

from brws.library.utils import get_leagues


def get_stats(season_end_year):
    for table_id in PlayerStatsTables:
        season = f'{season_end_year-1}-{season_end_year}'
        df = pd.read_csv(f'./nba/player_stats/{table_id}.csv')
        my_leagues = get_leagues(season_end_year)
        df = df[df['Season'] != season]
        for league in my_leagues:
            print(league, season_end_year, table_id)
            try:
                player_stats = PlayerStats(league, season_end_year, table_id, load=True)

                table = player_stats.get_table()
                table['Season'] = season
                table['League'] = league

                df = pd.concat([table, df], ignore_index=True)
            except Exception as e:
                print(e)

        df.to_csv(f'./nba/player_stats/{table_id}.csv',index=False)
        
        
if __name__ == '__main__':
    season_end_year = 2024
    get_stats(season_end_year)
