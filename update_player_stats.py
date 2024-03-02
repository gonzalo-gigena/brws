import pandas as pd
import requests

from action_utils import PATH, SEASON_END_YEAR, SEASON, LEAGUE
from brws.endpoints.League.PlayerStats import PlayerStats
from brws.endpoints.League.Tables import PlayerStatsTables

def get_stats(season_end_year):
    for table in PlayerStatsTables:
        df = pd.read_csv(f'{PATH}/player_stats/{table}.csv')
        df = df[df['Season'] != SEASON]

        print(LEAGUE, season_end_year, table)
        try:
            player_stats = PlayerStats(
                LEAGUE,
                season_end_year,
                table,
                load=True
            )

            stats = player_stats.get_table()
            stats['Season'] = SEASON
            stats['League'] = LEAGUE

            df = pd.concat([stats, df], ignore_index=True)
        except requests.HTTPError as e:
            print(e)

        df.to_csv(f'./{table}.csv',index=False)


if __name__ == '__main__':
    get_stats(SEASON_END_YEAR)
