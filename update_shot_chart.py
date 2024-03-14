import pandas as pd
import os

from action_utils import PATH, SEASON_END_YEAR, SEASON, LEAGUE, get_yesterdays_games
from brws.endpoints.Boxscores.ShotChart import ShotChart
from utils import STORAGE_DIRECTORY, is_file_empty, last_3_to_upper, req


def get_shot_charts(season_end_year):

    games, yesterdays_date = get_yesterdays_games(season_end_year)

    if len(games) == 0:
        return

    shot_chart_file_path = f'{PATH}/shot_chart.csv'
    shot_chart = pd.read_csv(shot_chart_file_path)

    for index in games.index:
        game_reference = games['Game Reference'][index]
        print(game_reference)

        shots = ShotChart(game_reference, load=True)
        tables = shots.get_tables()

        for table in tables:
            shots_by_team = shots.get_table(table)
            shots_by_team['Game Reference'] = game_reference
            shots_by_team['Season'] = SEASON
            shots_by_team['League'] = LEAGUE
            shots_by_team['Date'] = yesterdays_date

            shot_chart = pd.concat([shots_by_team, shot_chart], ignore_index=True)

    # Remove duplicate rows
    shot_chart = shot_chart.drop_duplicates()
    shot_chart.to_csv(shot_chart_file_path, index=False)


def get_all_shot_charts():
    num_req = 0
    already_fetched = set(fetched())
    schedule = pd.read_csv('./schedule.csv')
    for index in schedule.index:
        game_reference = schedule['Game Reference'][index]
        if game_reference in already_fetched:
            continue

        season = schedule['Season'][index]
        if season == '1995-1996':
            break

        print(game_reference)
        num_req = req(num_req)
        ShotChart(game_reference)

def fetched():
    games = []
    for root, _, files in os.walk(STORAGE_DIRECTORY):
        for file in files:
            path = os.path.join(root, file)
            if is_file_empty(path):
                print(f'Empty file: {file}')
                continue
            parts = file.split('-')
            if parts[0] == 'boxscores' and parts[1] == 'shot':
                games.append(last_3_to_upper(parts[3].split('.')[0]))
    return games

if __name__ == '__main__':
    get_all_shot_charts()
    #get_shot_charts(SEASON_END_YEAR)
