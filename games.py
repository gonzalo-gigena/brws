from time import time
import pandas as pd
from joblib import Parallel, delayed

from brws.endpoints.Boxscores.Stats import GameStats
from brws.library.constants import BOXSCORES_ADVANCED_COL, BOXSCORES_BASIC_COL, BOXSCORES_COMMON_COL
from brws.library.utils import data_from_table_name
from utils import req, fetched, calculate_time


def use_parallel(fun, data):
    result = Parallel(n_jobs=-1)(delayed(fun)(game_reference) for game_reference in data)
    return result

def get_games():
    schedule = pd.read_csv('./schedule.csv')
    filtered = schedule[schedule['Game Reference'].notna()]
    filtered = filtered.sort_values(by='Date', ascending=False)
    fetched_games = fetched()
    
    to_be_fetched = []
    for game in filtered['Game Reference'].values:
        if game not in fetched_games:
            to_be_fetched.append(game)
    
    chunk_size = 20

    def aux(game_reference):
        print(game_reference)
        GameStats(game_reference)
    
    for i in range(0, len(to_be_fetched), chunk_size):
        chunk = to_be_fetched[i:i + chunk_size - 1]
        print(i, i+chunk_size - 1)
        use_parallel(aux, chunk)
        req(19)


def create_rows(game_reference):
    stats = GameStats(game_reference, load=True)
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
            starter = index < 5
            if player_col == 'Player':
                starter = None

            player_name = table[player_col][index][0]
            player_reference = table[player_col][index][1].replace('.', '/').split('/')[3]
            minutes_played = table['MP'][index][0]

            new_row = {
                'Player Name': player_name,
                'Player Reference': player_reference,
                'Game Reference': game_reference,
                'Team': team,
                'Period': period,
                'Starter': starter,
                'MP': minutes_played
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
    fetched_games.sort(reverse=True)
    start_time = time()

    new_rows = use_parallel(create_rows, fetched_games[:100])
    for basic, advanced in new_rows:
        if len(basic):
            games_basic = pd.concat([games_basic, pd.DataFrame(basic)], ignore_index=True)
        if len(advanced):
            games_advanced = pd.concat([games_advanced, pd.DataFrame(advanced)], ignore_index=True)

    games_basic.to_csv('basic.csv', index=False)
    games_advanced.to_csv('advanced.csv', index=False)

    end_time = time()
    print(end_time - start_time)

def game_scores():
    df = pd.DataFrame(columns=['Game Reference', 'Home', 'Away'])

    fetched_games = fetched()
    fetched_games.sort(reverse=True)
    start_time = time()
    
    def scores(game_reference):
        try:
            print(game_reference)
            game = GameStats(game_reference, load=True)
            score = game.get_scores()
            new_row = {
                'Game Reference': game_reference, 
                'Home': score[1], 
                'Away': score[0]
            }
            return new_row
        except :
            print(f'Error: {game_reference}')
            # Play in
            return {}
    new_rows = use_parallel(scores, fetched_games)
    df = pd.concat([df, pd.DataFrame(new_rows)], ignore_index=True)

    df.to_csv('scores.csv', index=False)

    end_time = time()
    print(end_time - start_time)

if __name__ == '__main__':
    calculate_time()
    #fetched()
    #game_scores()
    get_games()
    #game_data()
