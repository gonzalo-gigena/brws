import os
import re
import pandas as pd

from brs.endpoints.Boxscores.Stats import GameStats
from utils import req, generate_directories


def get_games():
    num_requests = 0
    files = os.listdir('./schedule_by_month')
    files.sort(reverse=True)

    # Print the list of files
    for file in files:
        print(file)
        df = pd.read_csv('./schedule_by_month/' + file)
        rows = df[' ']  # Boxscore column
        for row in rows:
            try:
                # Define a regular expression pattern to match the desired substring
                pattern = r'/boxscores/(\d+[^\.]+)\.html'

                # Use re.search to find the match
                match = re.search(pattern, row)
                full_match = match.group(1)  # Get the full match from the first capturing group
                game_reference = re.search(r'(\d+[^\.]+)', full_match)[0]
                path = './games/' + game_reference + '.csv'
                if not os.path.exists(path):
                    num_requests = req(num_requests)
                    GameStats(game_reference)
                    with open(path, 'w') as file:
                        pass
            except Exception as e:
                print(e)


def get_path(period_type, stats_type, file_name):
    if period_type == 'game':
        return f'game-{stats_type}/{file_name}.csv'
    elif 'ot' in period_type:
        return f'game-ot/{file_name}.csv'
    return f'game-{period_type}/{file_name}.csv'


def get_file_name(game_reference, team_name, period_type):
    if 'ot' == period_type:
        return f'{game_reference}-{team_name}-{period_type}'
    return f'{game_reference}-{team_name}'


def game_data():
    directories = generate_directories(['game-'+elem for elem in ['advanced', 'basic', 'q1', 'q2', 'q3', 'q4', 'h1', 'h2', 'ot']])

    files = os.listdir('./games')
    for index, file in enumerate(files):
        game_reference = file.split('.')[0]
        print(index, game_reference)
        game = GameStats(game_reference)

        for table_name in game.get_tables():
            splits = table_name.split('-')
            team_name = splits[1]
            period_type = splits[2]
            stats_type = splits[3]

            file_name = get_file_name(game_reference, team_name, period_type)
            path = get_path(period_type, stats_type, file_name)

            if not os.path.exists(path):
                df = game.get_table(table_name)
                df.to_csv(path)


# calculate_time()
# get_games()
game_data()
