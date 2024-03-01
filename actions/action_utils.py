import pandas as pd
import requests


from brws.endpoints.League import ScheduleByMonth
from brws.endpoints.League.columns import SCHEDULE_BY_MONTH_COL
from brws.endpoints.Playoffs import Summary
from brws.endpoints.types_ import Leagues


SEASON_END_YEAR = 2024
PATH = './nba'
LEAGUE = Leagues.NATIONAL_BASKETBALL_ASSOCIATION
SEASON = f'{SEASON_END_YEAR - 1}-{SEASON_END_YEAR}'

def get_playoffs_by_year(season_end_year):
    try:
        df = pd.DataFrame(columns=['Game Reference', 'Series'])
        playoffs = Summary(
            Leagues.NATIONAL_BASKETBALL_ASSOCIATION,
            season_end_year,
            load=True,
        )
        df = pd.concat([df, playoffs.get_table()], ignore_index=True)
        return df
    except requests.exceptions.HTTPError:
        return pd.DataFrame(columns=['Game Reference', 'Series'])

def get_yesterdays_games(season_end_year):
    # Get today's date
    today_date = pd.Timestamp.now().date()

    # Get yesterday's date
    yesterdays_date = today_date - pd.Timedelta(days=1)

    month = yesterdays_date.month
    day = yesterdays_date.day
    year = yesterdays_date.year
    print(day, month, year)

    month_name = yesterdays_date.strftime('%B').lower()
    this_month_schedule = get_schedule(month_name, season_end_year)

    yesterdays_date = yesterdays_date.strftime('%Y-%m-%d')
    yesterdays_games = this_month_schedule[
        this_month_schedule['Date'] == yesterdays_date
    ]

    return yesterdays_games, yesterdays_date

def get_schedule(month, season_end_year):
    try:
        schedule = ScheduleByMonth(
            Leagues.NATIONAL_BASKETBALL_ASSOCIATION,
            season_end_year,
            month,
            load=True,
        )
        table = schedule.get_table()
        return table
    except requests.exceptions.HTTPError:
        return pd.DataFrame(columns=SCHEDULE_BY_MONTH_COL)
