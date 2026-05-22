import os
from time import sleep

import pandas as pd

from brws.library.constants import (
  FIRST_SEASON_YEAR,
  SEASON_END_YEAR,
  SLEEP_TIME,
  STORAGE_DIRECTORY,
)
from brws.library.utils import data_from_file_name, get_leagues

SCHEDULE_BY_MONTH_DIR = './schedule_by_month'


def req(num_request):
  count = num_request + 1
  if count > 0 and count % 20 == 0:
    print('SLEEP')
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
  for root, _, files in os.walk(STORAGE_DIRECTORY):
    for file in files:
      path = os.path.join(root, file)
      if is_file_empty(path):
        print(f'Empty file: {file}')
        continue
      parts = file.split('-')
      if parts[0] == 'boxscores':
        games.append(last_3_to_upper(parts[1].split('.')[0]))
  return games


def calculate_time(num_of_games):
  fetched_games = len(fetched())

  print(f'Total number of games {num_of_games}')
  print(f'Total number of games fetched {fetched_games}')
  print(f'{(fetched_games / num_of_games) * 100:.2f}%')

  seconds = (num_of_games - fetched_games) / 20 * SLEEP_TIME
  hours = int(seconds // 3600)
  minutes = int((seconds % 3600) // 60)
  seconds = int(seconds % 60)
  print(f'Time -> {hours}:{minutes}:{seconds}')


def iter_year_leagues(start_year=FIRST_SEASON_YEAR, end_year=SEASON_END_YEAR):
  for year in range(start_year, end_year + 1):
    for league in get_leagues(year):
      yield year, league


def iter_month_schedule_files(directory=SCHEDULE_BY_MONTH_DIR, usecols=None):
  for file in os.listdir(directory):
    league, season = data_from_file_name(file)
    df = pd.read_csv(os.path.join(directory, file), usecols=usecols)
    yield league, season, df


def load_schedule_from_months(directory=SCHEDULE_BY_MONTH_DIR, usecols=None):
  frames = []
  for league, season, df in iter_month_schedule_files(directory, usecols=usecols):
    if 'Game Reference' in df.columns:
      df = df[df['Game Reference'].notna()].copy()
    else:
      df = df.copy()
    df['League'] = league
    df['Season'] = season
    frames.append(df)
  return pd.concat(frames, ignore_index=True)


def read_csv_or_empty(path, columns=None):
  if not os.path.isfile(path):
    return pd.DataFrame(columns=columns) if columns else pd.DataFrame()
  return pd.read_csv(path)


def make_schedule_row(*, league, season, date, row, game_reference,
                      scores=None, playoffs=False, series=None):
  visitor_record = scores[0] if scores else None
  home_record = scores[1] if scores else None
  return {
      'League': league,
      'Season': season,
      'Date': date,
      'Start (ET)': row['Start (ET)'] if 'Start (ET)' in row else None,
      'Visitor': row['Visitor'],
      'Visitor PTS': int(row['Visitor PTS']),
      'Visitor Record': visitor_record,
      'Home': row['Home'],
      'Home PTS': int(row['Home PTS']),
      'Home Record': home_record,
      'Game Reference': game_reference,
      'OT': row['OT'],
      'Attendance': row['Attendance'],
      'Arena': row['Arena'],
      'Playoffs': playoffs,
      'Series': series,
  }
