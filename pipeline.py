import os
from time import sleep, time

import pandas as pd
from joblib import Parallel, delayed
from requests import exceptions

from brws.endpoints.Boxscores.Stats import Stats
from brws.endpoints.League.ScheduleByMonth import ScheduleByMonth
from brws.endpoints.Playoffs.Summary import Summary
from brws.library.constants import SEASON_END_YEAR
from utils import (
  FIRST_SEASON_YEAR,
  SCHEDULE_BY_MONTH_DIR,
  calculate_time,
  fetched,
  iter_month_schedule_files,
  iter_year_leagues,
  load_schedule_from_months,
  req,
)

GAMES_DATA_DIR = './games_data'
PLAYOFFS_CSV = './playoffs.csv'
SCHEDULE_CSV = './schedule.csv'
SCORES_CSV = './scores.csv'


class SchedulePipeline:
  """Fetches monthly schedules and playoffs, then merges them into schedule.csv."""

  def __init__(self,
               start_year=FIRST_SEASON_YEAR,
               end_year=SEASON_END_YEAR,
               schedule_dir=SCHEDULE_BY_MONTH_DIR,
               playoffs_path=PLAYOFFS_CSV,
               schedule_path=SCHEDULE_CSV,
               scores_path=SCORES_CSV):
    self.start_year = start_year
    self.end_year = end_year
    self.schedule_dir = schedule_dir
    self.playoffs_path = playoffs_path
    self.schedule_path = schedule_path
    self.scores_path = scores_path

    os.makedirs(self.schedule_dir, exist_ok=True)

  def fetch_playoffs(self):
    num_requests = 0
    df = pd.DataFrame(columns=['Game Reference', 'Series'])
    for year, league in iter_year_leagues(self.start_year, self.end_year):
      print(league, year)
      playoffs = Summary(league, year, load=True, process=True)
      if playoffs.fetched():
        num_requests = req(num_requests)
      df = pd.concat([df, playoffs.get_table()], ignore_index=True)
    df.to_csv(self.playoffs_path, index=False)

  def fetch_schedule(self):
    num_requests = 0
    for year, league in iter_year_leagues(self.start_year, self.end_year):
      print(league, year)
      schedule = ScheduleByMonth(league, year)
      if schedule.fetched():
        num_requests = req(num_requests)
      for month in schedule.get_months():
        path = os.path.join(self.schedule_dir, f'{league}-{year}-{month}.csv')
        print(month)
        month_schedule = ScheduleByMonth(league, year, month, load=True, process=True)
        month_schedule.get_table().to_csv(path)
        if month_schedule.fetched():
          num_requests = req(num_requests)

  def merge(self):
    df_playoffs = pd.read_csv(self.playoffs_path)
    playoffs_games = set(df_playoffs['Game Reference'].values)

    schedule = pd.DataFrame()
    for league, season, df in iter_month_schedule_files(self.schedule_dir):
      new_rows = []
      for index in df.index:
        game_reference = df['Game Reference'][index]
        if pd.isna(game_reference):
          continue

        is_playoffs = game_reference in playoffs_games
        series = (df_playoffs.loc[df_playoffs['Game Reference'] == game_reference, 'Series'].values[0]
                  if is_playoffs else None)

        new_rows.append({
            'League': league,
            'Season': season,
            'Date': df['Date'][index],
            'Start (ET)': df['Start (ET)'][index] if 'Start (ET)' in df.columns else None,
            'Visitor': df['Visitor'][index],
            'Visitor PTS': int(df['Visitor PTS'][index]),
            'Visitor Record': None,
            'Home': df['Home'][index],
            'Home PTS': int(df['Home PTS'][index]),
            'Home Record': None,
            'Game Reference': game_reference,
            'OT': df['OT'][index],
            'Attendance': df['Attendance'][index],
            'Arena': df['Arena'][index],
            'Playoffs': is_playoffs,
            'Series': series,
        })

      schedule = pd.concat([pd.DataFrame(new_rows), schedule], ignore_index=True)

    schedule = schedule.sort_values(by='Date', ascending=False)
    schedule.to_csv(self.schedule_path, index=False)

  def fill_records(self):
    schedule = pd.read_csv(self.schedule_path)
    scores = pd.read_csv(self.scores_path).set_index('Game Reference')

    schedule['Home Record'] = schedule['Game Reference'].map(scores['Home'])
    schedule['Visitor Record'] = schedule['Game Reference'].map(scores['Away'])

    schedule.to_csv(self.schedule_path, index=False)

  def run(self):
    self.fetch_schedule()
    self.fetch_playoffs()
    self.merge()


class GamesPipeline:
  """Fetches boxscore stats, then builds per-season game data and scores.csv."""

  def __init__(self,
               start_year=FIRST_SEASON_YEAR,
               end_year=SEASON_END_YEAR,
               schedule_dir=SCHEDULE_BY_MONTH_DIR,
               games_data_dir=GAMES_DATA_DIR,
               scores_path=SCORES_CSV):
    self.start_year = start_year
    self.end_year = end_year
    self.schedule_dir = schedule_dir
    self.games_data_dir = games_data_dir
    self.scores_path = scores_path

    os.makedirs(self.schedule_dir, exist_ok=True)
    os.makedirs(self.games_data_dir, exist_ok=True)

  def fetch_boxscores(self):
    schedule = load_schedule_from_months(self.schedule_dir, usecols=['Game Reference'])
    calculate_time(len(schedule))

    num_requests = 0
    fetched_games = set(fetched())
    to_be_fetched = [g for g in schedule['Game Reference'] if g not in fetched_games]

    for game_reference in to_be_fetched:
      try:
        print(game_reference)
        num_requests = req(num_requests)
        Stats(game_reference)
      except exceptions.RequestException as e:
        retry_after = int(e.response.headers.get('Retry-After', 3600))
        print('SLEEP ', retry_after)
        sleep(retry_after + 10)

  def build_game_data(self):
    fetched_games = set(fetched())
    schedule = load_schedule_from_months(self.schedule_dir, usecols=['Game Reference'])

    for year, league in iter_year_leagues(self.start_year, self.end_year):
      season = f'{year - 1}-{year}'
      season_games = schedule[(schedule['League'] == league.value) & (schedule['Season'] == season)]

      games = []
      all_fetched = True
      for game in season_games['Game Reference'].values:
        if game not in fetched_games:
          all_fetched = False
          break
        games.append(game)

      if all_fetched:
        print(league, season)
        self._game_data_by_season(league, season, games)

  def _game_data_by_season(self, league, season, games):
    start_time = time()
    new_rows = Parallel(n_jobs=-1)(delayed(self._build_game_rows)(game) for game in games)

    games_basic = pd.DataFrame()
    games_advanced = pd.DataFrame()
    for basic, advanced in new_rows:
      if len(basic):
        games_basic = pd.concat([games_basic, basic], ignore_index=True)
      if len(advanced):
        games_advanced = pd.concat([games_advanced, advanced], ignore_index=True)

    if len(games_basic):
      games_basic.to_csv(os.path.join(self.games_data_dir, f'{league}_{season}_basic.csv'), index=False)
    if len(games_advanced):
      games_advanced.to_csv(os.path.join(self.games_data_dir, f'{league}_{season}_advanced.csv'), index=False)

    print(time() - start_time)

  @staticmethod
  def _build_game_rows(game_reference):
    stats = Stats(game_reference, process=True)
    print(game_reference)
    return stats.get_table('basic'), stats.get_table('advanced')

  def build_scores(self):
    fetched_games = fetched()
    fetched_games.sort(reverse=True)

    start_time = time()
    new_rows = Parallel(n_jobs=-1)(delayed(self._score_for)(game) for game in fetched_games)
    df = pd.DataFrame(new_rows, columns=['Game Reference', 'Home', 'Away'])
    df.to_csv(self.scores_path, index=False)
    print(time() - start_time)

  @staticmethod
  def _score_for(game_reference):
    try:
      print(game_reference)
      game = Stats(game_reference, process=True)
      score = game.get_table('scores')
      return {
          'Game Reference': game_reference,
          'Home': score[1],
          'Away': score[0],
      }
    except BaseException:
      # Play-in or other unexpected response shape.
      print(f'Error: {game_reference}')
      return {}

  def run(self):
    self.fetch_boxscores()
    self.build_game_data()
    self.build_scores()


class Pipeline:
  """Full data pipeline: schedule + games."""

  def __init__(self, start_year=FIRST_SEASON_YEAR, end_year=SEASON_END_YEAR):
    self.schedule = SchedulePipeline(start_year, end_year)
    self.games = GamesPipeline(start_year, end_year)

  def run(self):
    self.schedule.run()
    self.games.run()
    self.schedule.fill_records()


if __name__ == '__main__':
  Pipeline().run()
