import os
import requests
import pandas as pd

from brws.endpoints.Boxscores.ByDate import ByDate
from brws.endpoints.Boxscores.Stats import Stats
from brws.endpoints.League.ScheduleByMonth import ScheduleByMonth
from brws.endpoints.Playoffs import Playoffs
from brws.endpoints.types_ import Leagues
from brws.library.constants import SCHEDULE_COL
from utils import req


def get_playoffs_by_year(season_end_year):
    try:
        df = pd.DataFrame(columns=['Game Reference', 'Series'])
        playoffs = Playoffs(
            Leagues.NATIONAL_BASKETBALL_ASSOCIATION,
            season_end_year,
            load=True,
            rewrite=True
        )
        df = pd.concat([df, playoffs.get_table()], ignore_index=True)
        return df
    except requests.exceptions.HTTPError:
        return pd.DataFrame(columns=['Game Reference', 'Series'])

def get_yesterdays_games():
    # Get today's date
    today_date = pd.Timestamp.now().date()

    # Get yesterday's date
    yesterday_date = today_date - pd.Timedelta(days=1)

    month = yesterday_date.month
    day = yesterday_date.day
    year = yesterday_date.year

    yesterdays_games = ByDate(day, month, year, load=True).get_table()
    return yesterdays_games, yesterday_date

def get_schedule(yesterdays_date, season_end_year):
    month_name = yesterdays_date.strftime('%B').lower()
    try:
        schedule = ScheduleByMonth(
            Leagues.NATIONAL_BASKETBALL_ASSOCIATION,
            season_end_year,
            month=month_name,
            load=True,
            rewrite=True,
        )
        table = schedule.get_table()
        return table
    except requests.exceptions.HTTPError:
        return pd.DataFrame(columns=SCHEDULE_COL)

def merge_schedule(season_end_year):
    schedule = pd.read_csv('./schedule.csv')

    df_playoffs = get_playoffs_by_year(season_end_year)
    playoffs_games = set(df_playoffs['Game Reference'].values)

    games, yesterdays_date = get_yesterdays_games()
    date = yesterdays_date.strftime('%Y-%m-%d')

    this_month_schedule = get_schedule(yesterdays_date, season_end_year)
    this_month_schedule_games = set(this_month_schedule['Game Reference'].dropna().values)

    league = Leagues.NATIONAL_BASKETBALL_ASSOCIATION
    season = f'{season_end_year - 1}-{season_end_year}'

    new_rows = []
    for index in games.index:
        game_reference = games['Game Reference'][index]
        game = Stats(game_reference, load=True)

        playoffs = False
        series = None
        if game_reference in playoffs_games:
            playoffs = True
            series = df_playoffs.loc[df_playoffs['Game Reference'] == game_reference, 'Series'].values[0]

        start = None
        attendance = None
        arena = None
        if game_reference in this_month_schedule_games:
            row = this_month_schedule[this_month_schedule['Game Reference'] == game_reference]
            start = row['Start (ET)'].values[0]
            attendance = row['Attendance'].values[0]
            arena = row['Arena'].values[0]

        score = game.get_table('scores')
        home_record = score[1]
        away_record = score[0]

        new_row = {
            'League': league,
            'Season': season,
            'Date': date,
            'Start (ET)': start,
            'Visitor': games['Visitor'][index],
            'Visitor PTS': games['Visitor PTS'][index],
            'Visitor Record': away_record,
            'Home': games['Home'][index],
            'Home PTS': games['Home PTS'][index],
            'Home Record': home_record,
            'Game Reference': game_reference,
            'OT': games['OT'][index],
            'Attendance': attendance,
            'Arena': arena,
            'Playoffs': playoffs,
            'Series': series
        }
        new_rows.append(new_row)
    schedule = pd.concat([schedule, pd.DataFrame(new_rows)], ignore_index=True)

    schedule = schedule.sort_values(by='Date', ascending=False)
    schedule.to_csv('schedule.csv', index=False)


if __name__ == '__main__':
    season_end_year = 2024
    merge_schedule(season_end_year)
