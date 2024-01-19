import pandas as pd
from time import time
from joblib import Parallel, delayed

from brs.endpoints.Boxscores.Stats import GameStats
from brs.library.constants import BOXSCORES_ADVANCED_COL, BOXSCORES_BASIC_COL, BOXSCORES_COMMON_COL
from brs.library.utils import data_from_table_name
from utils import req, fetched, calculate_time


def get_games():
    num_requests = 0
    schedule = pd.read_csv('./schedule.csv')
    filtered = schedule[schedule['Game Reference'].notna()]
    filtered = filtered.sort_values(by='Date', ascending=False)

    for index in filtered.index:
        game_reference = filtered['Game Reference'][index]
        was_fetched = GameStats(game_reference).fetched()
        if was_fetched:
            date = filtered['Date'][index]
            print(date, game_reference)
            num_requests = req(num_requests)


def create_rows(game_reference):
    stats = GameStats(game_reference)
    print(game_reference)

    basic_rows = []
    advanced_rows = []

    tables = stats.get_tables()
    for table_name in tables:
        table = stats.get_table(table_name)
        team, period, type_ = data_from_table_name(table_name)

        rows = []
        row_columns = BOXSCORES_BASIC_COL if type_ == 'basic' else BOXSCORES_ADVANCED_COL
        table_columns = table.columns

        for index in table.index:
            # Old games have a column named Players instead of starters
            player_col = 'Starters' if 'Starters' in table_columns else 'Player'
            starter = True if index < 5 else False
            if player_col == 'Player':
                starter = None

            player_name = table[player_col][index][0]
            player_reference = table[player_col][index][1].replace('.', '/').split('/')[3]
            mp = table['MP'][index][0]

            new_row = {
                'Player Name': player_name,
                'Player Reference': player_reference,
                'Game Reference': game_reference,
                'Team': team,
                'Period': period,
                'Starter': starter,
                'MP': mp
            }

            for column in row_columns:
                new_row[column] = None if column not in table_columns else table[column][index][0]
            rows.append(new_row)

        if type_ == 'basic':
            basic_rows = basic_rows + rows
        else:
            advanced_rows = advanced_rows + rows

    return basic_rows, advanced_rows


def game_data():
    games_basic = pd.DataFrame(columns=BOXSCORES_COMMON_COL + BOXSCORES_BASIC_COL)
    games_advanced = pd.DataFrame(columns=BOXSCORES_COMMON_COL + BOXSCORES_ADVANCED_COL)

    fetched_games = fetched()
    fetched_games.sort()
    start_time = time()

    new_rows = Parallel(n_jobs=-1)(delayed(create_rows)(game_reference) for game_reference in fetched_games[:100])
    # with ProcessPoolExecutor(max_workers=8) as executor:
    #    # Submit tasks to the process pool
    #    new_rows = list(executor.map(create_rows, fetched_games))
    for basic, advanced in new_rows:
        if len(basic):
            games_basic = pd.concat([games_basic, pd.DataFrame(basic)], ignore_index=True)
        if len(games_advanced):
            games_advanced = pd.concat([games_advanced, pd.DataFrame(advanced)], ignore_index=True)

    games_basic.to_csv('basic.csv', index=False)
    games_advanced.to_csv('advanced.csv', index=False)

    end_time = time()
    print(end_time - start_time)


if __name__ == '__main__':
    calculate_time()
    get_games()
    # game_data()
