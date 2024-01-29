from time import time
import pandas as pd
from joblib import Parallel, delayed

from brws.endpoints.Boxscores.Stats import GameStats
from brws.library.constants import BOXSCORES_ADVANCED_COL, BOXSCORES_BASIC_COL, BOXSCORES_COMMON_COL
from brws.library.utils import data_from_table_name, get_leagues
from utils import req, fetched, calculate_time


def use_parallel(fun, data):
    result = Parallel(n_jobs=-1)(delayed(fun)(d) for d in data)
    return result

def get_games():
    num_requests = 0
    schedule = pd.read_csv('./schedule.csv')
    filtered = schedule[schedule['Game Reference'].notna()]
    filtered = filtered['Game Reference']
    fetched_games = set(fetched())

    to_be_fetched = []
    for game in filtered:
        if game not in fetched_games:
            to_be_fetched.append(game)

    for game_reference in to_be_fetched:
        num_requests = req(num_requests)
        GameStats(game_reference)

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


def game_data_by_season(league, season, games):
    games_basic = pd.DataFrame(columns=BOXSCORES_COMMON_COL + BOXSCORES_BASIC_COL)
    games_advanced = pd.DataFrame(columns=BOXSCORES_COMMON_COL + BOXSCORES_ADVANCED_COL)

    start_time = time()
    new_rows = Parallel(n_jobs=-1)(delayed(create_rows)(game) for game in games)
    for basic, advanced in new_rows:
        if len(basic):
            games_basic = pd.concat([games_basic, pd.DataFrame(basic)], ignore_index=True)
        if len(advanced):
            games_advanced = pd.concat([games_advanced, pd.DataFrame(advanced)], ignore_index=True)
    
    if len(games_basic):
        games_basic.to_csv(f'games_data/{league}_{season}_basic.csv', index=False)
    if len(games_advanced):
        games_advanced.to_csv(f'games_data/{league}_{season}_advanced.csv', index=False)

    end_time = time()
    print(end_time - start_time)

def game_data():
    
    fetched_games = set(fetched())
    schedule = pd.read_csv('./schedule.csv')

    for year in range(1947, 2024):
        my_leagues = get_leagues(year)
        for league in my_leagues:
            season = f'{year-1}-{year}'
            season_games = schedule[(schedule['League'] == league.value) & (schedule['Season'] == season)]
            games = []
            check = True
            for game in season_games['Game Reference'].values:
                if  game not in fetched_games:
                    check = False
                    break
                else:
                    games.append(game)
            if check:
                print(league, season)
                game_data_by_season(league, season, games)
                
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
    new_rows = Parallel(n_jobs=-1)(delayed(scores)(game) for game in fetched_games)
    df = pd.concat([df, pd.DataFrame(new_rows)], ignore_index=True)

    df.to_csv('scores.csv', index=False)

    end_time = time()
    print(end_time - start_time)

if __name__ == '__main__':
    calculate_time()
    #fetched()
    #game_scores()
    #get_games()
    game_data()
