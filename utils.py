import os
from time import sleep
import pandas as pd
import ast

SLEEP_TIME = 70
DEBUG_STORAGE = './brs/library/debug/debug_storage'


def req(num_request):
    count = num_request + 1
    if count > 0 and count % 20 == 0:
        print('Sleep')
        sleep(SLEEP_TIME)
    return count


def last_3_to_upper(original_string):
    # Slice the string up to the last 3 characters
    first_part = original_string[:-3]

    # Convert the last 3 characters to uppercase
    last_part_upper = original_string[-3:].upper()

    # Concatenate the two parts
    result_string = first_part + last_part_upper
    return result_string


def is_file_empty(file_path):
    return os.path.getsize(file_path) == 0


def fetched():
    games = []
    for root, dirs, files in os.walk(DEBUG_STORAGE):
        for file in files:
            #path = os.path.join(root, file)
            #if is_file_empty(path):
            #    os.remove(path)
            #    continue
            parts = file.replace('.', '-').split('-')
            if parts[0] == 'boxscores':
                games.append(last_3_to_upper(parts[1]))
    return games


def calculate_time():
    df = pd.read_csv('./schedule.csv')
    filtered = df[df['Game Reference'].notna()]
    num_of_games = len(filtered)

    fetched_games = len(fetched())

    print(f'Total number of games {num_of_games}')
    print(f'Total number of games fetched {fetched_games}')
    print(f'{(fetched_games / num_of_games) * 100:.2f}%')

    seconds = ((num_of_games - fetched_games) / 20 * SLEEP_TIME)
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    seconds = int(seconds % 60)
    print(f'Time -> {hours}:{minutes}:{seconds}')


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


def get_reference(s):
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
