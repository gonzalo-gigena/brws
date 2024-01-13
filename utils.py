import os
from time import sleep
import pandas as pd
import ast

from brs.endpoints.types_ import Leagues

SLEEP_TIME = 70


def req(num_request):
    count = num_request + 1
    if count > 0 and count % 20 == 0:
        print('Sleep')
        sleep(SLEEP_TIME)
    return count


def calculate_time():
    files = os.listdir('./schedule_by_month')

    num_of_games = 0
    # Print the list of files
    for file in files:
        df = pd.read_csv('./schedule_by_month/' + file)
        row_count = len(df)
        num_of_games = row_count + num_of_games

    games_processed = len(os.listdir('./games'))

    print(f'Total number of games {num_of_games}')
    print(f'Total number of processed {games_processed}')
    print(f'{(games_processed / num_of_games) * 100:.2f}%')

    seconds = ((num_of_games - games_processed) / 20 * SLEEP_TIME)
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    seconds = int(seconds % 60)
    print(f'Time -> {hours}:{minutes}:{seconds}')


def get_leagues(year):
    if 1947 <= year <= 1949:
        return [Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA]
    elif 1968 <= year <= 1976:
        return [Leagues.NATIONAL_BASKETBALL_ASSOCIATION, Leagues.AMERICAN_BASKETBALL_ASSOCIATION]

    return [Leagues.NATIONAL_BASKETBALL_ASSOCIATION]


def generate_directories(directories):
    for directory in directories:
        cwd = os.getcwd()
        new_dir = os.path.join(cwd, directory)
        if not os.path.exists(new_dir):
            os.mkdir(new_dir)


def get_date(s):
    tuple_value = ast.literal_eval(s)
    # month=11&day=1&year=1991 -> [month=11, day=1, year=1991]
    string_date = tuple_value[1].split('?')[1].split('&')
    month = int(string_date[0].split('=')[1])
    day = int(string_date[1].split('=')[1])
    year = int(string_date[2].split('=')[1])
    date = pd.to_datetime(f'{year}-{month}-{day}', format='%Y-%m-%d')
    return date


def get_team(s):
    tuple_value = ast.literal_eval(s)
    string_team = tuple_value[1].split('/')
    team = string_team[2]
    return team


def get_game_reference(s):
    tuple_value = ast.literal_eval(s)
    if tuple_value[1] == '' or tuple_value[1] is None:
        return None
    string_reference = tuple_value[1].replace('.', '/').split('/')
    game_reference = string_reference[2]
    return game_reference


def first_elem(s, type_of='string'):
    tuple_value = ast.literal_eval(s)
    if tuple_value[0] == '' or tuple_value[0] is None:
        return None
    if type_of == 'int':
        return int(tuple_value[0].replace(',', ''))
    return tuple_value[0]
