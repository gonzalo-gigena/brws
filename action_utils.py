import os
import pandas as pd
import requests

from datetime import datetime
from brws.endpoints.League.ScheduleByMonth import ScheduleByMonth
from brws.endpoints.Playoffs.Summary import Summary
from brws.endpoints.Playoffs.Tables import SummaryTables
from brws.endpoints.types_ import Leagues


SEASON_END_YEAR = datetime.now().year if datetime.now().month <= 9 else datetime.now().year - 1 
PATH = './nba'
LEAGUE = Leagues.NATIONAL_BASKETBALL_ASSOCIATION
SEASON = f'{SEASON_END_YEAR - 1}-{SEASON_END_YEAR}'

def read_csv_or_create(file_path):
    if not os.path.isfile(file_path):
        # If it doesn't exist, create an empty DataFrame and save it as a CSV
        df = pd.DataFrame()  # You can also specify columns if needed
    return pd.read_csv(file_path)

def get_playoffs_by_year(season_end_year):
    try:
        df = pd.DataFrame(columns=['Game Reference', 'Series'])
        playoffs = Summary(
            Leagues.NATIONAL_BASKETBALL_ASSOCIATION,
            season_end_year,
            load=True,
        )
        df = pd.concat([df, playoffs.get_table(SummaryTables.SERIES)], ignore_index=True)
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

    if not len(this_month_schedule):
        return this_month_schedule, yesterdays_date

    yesterdays_date = yesterdays_date.strftime('%Y-%m-%d')
    yesterdays_games = this_month_schedule[
        this_month_schedule['Date'] == yesterdays_date
    ]
    yesterdays_games = yesterdays_games.reset_index(drop=True)
    return yesterdays_games, yesterdays_date

def get_schedule(month, season_end_year):
    try:
        schedule = ScheduleByMonth(
            Leagues.NATIONAL_BASKETBALL_ASSOCIATION,
            season_end_year,
            month,
            load=True,
            rewrite=True,
            Save=True
        )
        table = schedule.get_table()
        return table
    except requests.exceptions.HTTPError:
        return pd.DataFrame()
