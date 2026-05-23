"""Daily delta updates for the './nba' CSV repository."""

import argparse
import os
import sys

import pandas as pd
import requests

from brws.endpoints.Boxscores.ShotChart import ShotChart
from brws.endpoints.Boxscores.Stats import Stats
from brws.endpoints.League.PlayerStats import PlayerStats
from brws.endpoints.League.ScheduleByMonth import ScheduleByMonth
from brws.endpoints.League.Tables import PlayerStatsTables
from brws.endpoints.Playoffs.Summary import Summary
from brws.endpoints.Playoffs.Tables import SummaryTables
from brws.endpoints.types_ import Leagues
from brws.library.constants import SEASON_END_YEAR
from utils import make_schedule_row, read_csv_or_empty

REPO_PATH = './nba'
PLAYOFFS_COLUMNS = ['Game Reference', 'Series']


class NbaRepoUpdater:
  """Applies daily delta updates to the './nba' CSV repository."""

  def __init__(self,
               repo_path=REPO_PATH,
               league=Leagues.NATIONAL_BASKETBALL_ASSOCIATION,
               season_end_year=SEASON_END_YEAR):
    self.repo_path = repo_path
    self.league = league
    self.season_end_year = season_end_year
    self.season = f'{season_end_year - 1}-{season_end_year}'

    self.schedule_path = os.path.join(repo_path, 'schedule.csv')
    self.shot_chart_path = os.path.join(repo_path, 'shot_chart.csv')
    self.boxscores_dir = os.path.join(repo_path, 'boxscores_by_year')
    self.player_stats_dir = os.path.join(repo_path, 'player_stats')

    os.makedirs(self.boxscores_dir, exist_ok=True)
    os.makedirs(self.player_stats_dir, exist_ok=True)

    # Cached per-instance so multiple update_* calls share one fetch.
    self._yesterdays_games = None
    self._yesterdays_date = None
    self._playoffs = None

  def _fetch_month_schedule(self, month):
    try:
      schedule = ScheduleByMonth(
          self.league, self.season_end_year, month,
          load=True, rewrite=True, save=True, process=True,
      )
      return schedule.get_table()
    except requests.exceptions.HTTPError:
      return pd.DataFrame()

  def _fetch_playoffs(self):
    if self._playoffs is not None:
      return self._playoffs
    try:
      playoffs = Summary(
          self.league, self.season_end_year, load=True, process=True,
      )
      self._playoffs = pd.concat(
          [pd.DataFrame(columns=PLAYOFFS_COLUMNS),
           playoffs.get_table(SummaryTables.SERIES)],
          ignore_index=True,
      )
    except requests.exceptions.HTTPError:
      self._playoffs = pd.DataFrame(columns=PLAYOFFS_COLUMNS)
    return self._playoffs

  def _fetch_yesterdays_games(self):
    if self._yesterdays_games is not None:
      return self._yesterdays_games, self._yesterdays_date

    yesterday = pd.Timestamp.now().date() - pd.Timedelta(days=1)
    print(yesterday.day, yesterday.month, yesterday.year)
    month_schedule = self._fetch_month_schedule(yesterday.strftime('%B').lower())

    yesterday_str = yesterday.strftime('%Y-%m-%d')
    if not len(month_schedule):
      games = month_schedule
    else:
      games = month_schedule[month_schedule['Date'] == yesterday_str].reset_index(drop=True)

    self._yesterdays_games = games
    self._yesterdays_date = yesterday_str
    return games, yesterday_str

  def update_schedule_and_boxscores(self):
    games, yesterdays_date = self._fetch_yesterdays_games()
    if not len(games):
      return

    df_playoffs = self._fetch_playoffs()
    playoffs_games = set(df_playoffs['Game Reference'].values)

    basic_path = os.path.join(self.boxscores_dir, f'{self.league}_{self.season}_basic.csv')
    advanced_path = os.path.join(self.boxscores_dir, f'{self.league}_{self.season}_advanced.csv')

    games_basic = read_csv_or_empty(basic_path)
    games_advanced = read_csv_or_empty(advanced_path)
    schedule = read_csv_or_empty(self.schedule_path)

    new_rows = []
    for _, row in games.iterrows():
      game_reference = row['Game Reference']
      print(game_reference)
      stats = Stats(game_reference, load=True, process=True)

      is_playoffs = game_reference in playoffs_games
      series = None
      if is_playoffs:
        series = df_playoffs.loc[
            df_playoffs['Game Reference'] == game_reference, 'Series'
        ].values[0]

      new_rows.append(make_schedule_row(
          league=self.league, season=self.season,
          date=yesterdays_date, row=row,
          game_reference=game_reference,
          scores=stats.get_table('scores'),
          playoffs=is_playoffs, series=series,
      ))

      games_basic = pd.concat([stats.get_table('basic'), games_basic], ignore_index=True)
      games_advanced = pd.concat([stats.get_table('advanced'), games_advanced], ignore_index=True)

    schedule = pd.concat([pd.DataFrame(new_rows), schedule], ignore_index=True)
    schedule = schedule.drop_duplicates().sort_values(by='Date', ascending=False)
    games_basic = games_basic.drop_duplicates()
    games_advanced = games_advanced.drop_duplicates()

    schedule.to_csv(self.schedule_path, index=False)
    games_basic.to_csv(basic_path, index=False)
    games_advanced.to_csv(advanced_path, index=False)

  def update_shot_chart(self):
    games, yesterdays_date = self._fetch_yesterdays_games()
    if not len(games):
      return

    shot_chart = read_csv_or_empty(self.shot_chart_path)

    for _, row in games.iterrows():
      game_reference = row['Game Reference']
      print(game_reference)
      shots = ShotChart(game_reference, load=True, process=True)

      for table_name in shots.get_tables():
        shots_by_team = shots.get_table(table_name).copy()
        shots_by_team['Game Reference'] = game_reference
        shots_by_team['Season'] = self.season
        shots_by_team['League'] = self.league
        shots_by_team['Date'] = yesterdays_date
        shot_chart = pd.concat([shots_by_team, shot_chart], ignore_index=True)

    shot_chart = shot_chart.drop_duplicates()
    shot_chart.to_csv(self.shot_chart_path, index=False)

  def update_player_stats(self):
    for table_id in PlayerStatsTables:
      path = os.path.join(self.player_stats_dir, f'{table_id}.csv')
      df = read_csv_or_empty(path)
      if 'Season' in df.columns:
        df = df[df['Season'] != self.season]

      print(self.league, self.season_end_year, table_id)
      try:
        player_stats = PlayerStats(
            self.league, table_id, self.season_end_year,
            load=True, process=True,
        )
        stats = player_stats.get_table()
        stats['Season'] = self.season
        stats['League'] = self.league
        df = pd.concat([stats, df], ignore_index=True)
      except requests.HTTPError as e:
        # Don't overwrite the file when the refresh fails — that would drop
        # the current season's rows we just filtered out without replacing them.
        print(e)
        continue

      df.to_csv(path, index=False)

  def run(self):
    self.update_schedule_and_boxscores()
    self.update_shot_chart()
    self.update_player_stats()


# Maps a CLI task name to the corresponding NbaRepoUpdater method. Each
# GitHub Actions workflow invokes exactly one of these, which keeps the
# per-run request count bounded and lets us stagger them in cron.
TASKS = {
    'schedule_and_boxscores': NbaRepoUpdater.update_schedule_and_boxscores,
    'shot_chart': NbaRepoUpdater.update_shot_chart,
    'player_stats': NbaRepoUpdater.update_player_stats,
    'all': NbaRepoUpdater.run,
}


def _parse_args(argv):
  parser = argparse.ArgumentParser(description=__doc__)
  parser.add_argument(
      'task',
      nargs='?',
      default='all',
      choices=sorted(TASKS),
      help='Which update to run (default: all).',
  )
  return parser.parse_args(argv)


def main(argv=None):
  args = _parse_args(argv)
  TASKS[args.task](NbaRepoUpdater())


if __name__ == '__main__':
  main(sys.argv[1:])
