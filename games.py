import os
import pandas as pd
from time import time
from concurrent.futures import ProcessPoolExecutor

from brs.endpoints.Boxscores.Stats import GameStats
from utils import req, data_from_table_name, calculate_time

def get_games():
    num_requests = 0
    schedule = pd.read_csv('./schedule.csv')
    filtered = schedule[schedule['Game Reference'].notna()]
    filtered = filtered.sort_values(by='Date')
    
    for index in filtered.index:
        game_reference = filtered['Game Reference'][index]
        path = './games/' + game_reference + '.csv'
        if not os.path.exists(path):
            num_requests = req(num_requests)
            date = filtered['Date'][index]
            print(date, game_reference)
            GameStats(game_reference)
            with open('./games/' + game_reference + '.csv', 'w') as file:
                pass


def create_rows(game_reference):
    stats = GameStats(game_reference)
    print(game_reference)
    
    basic_columns = ['MP', 'FG', 'FGA', 'FG%', '3P', '3PA', '3P%', 'FT',
        'FTA', 'FT%', 'ORB', 'DRB', 'TRB', 'AST', 'STL', 'BLK', 'TOV', 'PF', 'PTS', '+/-'
    ]
    advanced_columns = [
        'MP', 'TS%', 'eFG%', '3PAr', 'FTr', 'ORB%', 'DRB%', 'TRB%',
        'AST%', 'STL%', 'BLK%', 'TOV%', 'USG%', 'ORtg', 'DRtg', 'BPM'
    ]
    
    basic = []
    advanced = []
 
    tables = stats.get_tables()
    for table_name in tables:
        table = stats.get_table(table_name)
        team, period, type_ = data_from_table_name(table_name)
        rows = []
        row_col = basic_columns if type_ =='basic' else advanced_columns
        table_col = table.columns
        for index in table.index:
            player_col = 'Starters' if 'Starters' in table_col else 'Player'
            starter = True if index < 5 else False
            if player_col == 'Player':
                starter = None
            player_name = table[player_col][index][0]
            player_reference = table[player_col][index][1].replace('.', '/').split('/')[3]
            
            new_row = {
                'Player Name': player_name,
                'Player Reference': player_reference,
                'Game Reference': game_reference,
                'Team': team,
                'Period': period,
                'Starter': starter,
            }

            for column in row_col:
                new_row[column] = None if column not in table_col else table[column][index][0]
            rows.append(new_row)
        if type_ == 'basic':
            basic = basic + rows
        else:
            advanced = advanced + rows
    return basic, advanced

def game_data():
    columns_basic = [
        'Player Name','Player Reference', 'Starter', 'MP', 'FG', 'FGA', 'FG%', '3P', '3PA', '3P%', 'FT',
        'FTA', 'FT%', 'ORB', 'DRB', 'TRB', 'AST', 'STL', 'BLK', 'TOV', 'PF', 'PTS', '+/-'
    ]
    games_basic = pd.DataFrame(columns=columns_basic)
    
    columns_advanced = [
        'Player Name','Player Reference', 'Starter', 'MP', 'TS%', 'eFG%', '3PAr', 'FTr', 'ORB%', 'DRB%', 'TRB%',
        'AST%', 'STL%', 'BLK%', 'TOV%', 'USG%', 'ORtg', 'DRtg', 'BPM'
    ]
    games_advanced = pd.DataFrame(columns=columns_advanced)
    
    fetched_games = [reference.split('.')[0] for reference in os.listdir('./games')][:100]
    #fetched_games = ['195012170FTW']
    start_time = time()
    with ProcessPoolExecutor(max_workers=10) as executor:
        # Submit tasks to the process pool
        new_rows = list(executor.map(create_rows, fetched_games))
        for basic, advanced in new_rows:
            games_basic = pd.concat([games_basic, pd.DataFrame(basic)], ignore_index=True)
            games_advanced = pd.concat([games_advanced, pd.DataFrame(advanced)], ignore_index=True)

    games_basic.to_csv('games-basic.csv', index=False)
    games_advanced.to_csv('games-advanced.csv', index=False)
    end_time = time()
    print(end_time-start_time)

if __name__ == '__main__':
    # calculate_time()
    get_games()
    #game_data()
    #calculate_time()