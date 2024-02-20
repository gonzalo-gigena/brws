import os
from time import sleep
import pandas as pd

SLEEP_TIME = 70
STORAGE_DIRECTORY = './storage'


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
    games = set()
    for root, _, files in os.walk(STORAGE_DIRECTORY):
        for file in files:
            path = os.path.join(root, file)
            if is_file_empty(path):
                print(f'Empty file: {file}')
                continue
            parts = file.split('-')
            if parts[0] == 'boxscores':
                game_reference = last_3_to_upper(parts[1].split('.')[0])
                if len(game_reference) == 12:
                    games.add(game_reference)
            
    return games


def calculate_time():
    df = pd.read_csv('./schedule.csv')
    num_of_games = len(df)

    fetched_games = len(fetched())

    print(f'Total number of games {num_of_games}')
    print(f'Total number of games fetched {fetched_games}')
    print(f'{(fetched_games / num_of_games) * 100:.2f}%')

    seconds = (num_of_games - fetched_games) / 20 * SLEEP_TIME
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    seconds = int(seconds % 60)
    print(f'Time -> {hours}:{minutes}:{seconds}')
