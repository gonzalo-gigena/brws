import os
import pandas as pd

from brs.endpoints.League.ScheduleByMonth import ScheduleByMonth
from brs.endpoints.Playoffs import Playoffs
from utils import req, get_date, get_team, first_elem, get_game_reference, get_leagues


def check_integrity():
    num_requests = 0
    for year in range(1947, 2025):
        my_leagues = get_leagues(year)
        for league in my_leagues:
            num_requests = req(num_requests)
            schedule = ScheduleByMonth(league, year)
            months = schedule.get_months()

            for month in months:
                path = f'schedule_by_month/{league}-{year}-{month}.csv'

                if not os.path.exists(path):
                    print(f'No schedule for {league}-{year}-{month}.csv')


def get_playoffs():
    num_requests = 0
    df = pd.DataFrame(columns=['Game Reference', 'Series'])
    for year in range(1947, 2024):
        my_leagues = get_leagues(year)
        for league in my_leagues:
            print(league, year)
            num_requests = req(num_requests)
            playoffs = Playoffs(league, year)
            df = pd.concat([df, playoffs.get_data()], ignore_index=True)
    df.to_csv('playoffs.csv', index=False)


def get_schedule():
    num_requests = 0

    for year in range(2024, 2025):
        my_leagues = get_leagues(year)
        for league in my_leagues:
            num_requests = req(num_requests)
            schedule = ScheduleByMonth(league, year)
            months = schedule.get_months()
            for month in months:
                path = f'schedule_by_month/{league}-{year}-{month}.csv'

                if not os.path.exists(path):
                    num_requests = req(num_requests)
                    schedule = ScheduleByMonth(league, year, month)
                    table = schedule.get_table()
                    table.to_csv(path)


def merge_schedule():
    columns = ['League', 'Season', 'Date', 'Start (ET)', 'Visitor', 'Visitor PTS', 'Visitor Record', 'Home', 'Home PTS',
               'Home Record', 'Game Reference', 'OT', 'Attendance', 'Arena']
    schedule = pd.DataFrame(columns=columns)

    files = os.listdir('./schedule_by_month')

    for file in files:
        new_rows = []
        df = pd.read_csv('./schedule_by_month/' + file)
        df_playoffs = pd.read_csv('./playoffs.csv')
        print(file)
        splits = file.split('-')
        league = splits[0]
        year = int(splits[1])
        season = f'{year - 1}-{year}'
        for index in df.index:
            game_reference = get_game_reference(df[' '][index])
            playoffs = False
            series = None
            if game_reference in df_playoffs['Game Reference'].values:
                playoffs = True
                series = df_playoffs.loc[df_playoffs['Game Reference'] == game_reference, 'Series'].values[0]
            new_row = {
                'League': league,
                'Season': season,
                'Date': get_date(df['Date'][index]),
                'Start (ET)': first_elem(df['Start (ET)'][index]) if 'Start (ET)' in df.columns else None,
                'Visitor': get_team(df['Visitor/Neutral'][index]),
                'Visitor PTS': first_elem(df['PTS'][index], 'int'),
                'Visitor Record': '',
                'Home': get_team(df['Home/Neutral'][index]),
                'Home PTS': first_elem(df['PTS.1'][index], 'int'),
                'Home Record': '',
                'Game Reference': game_reference,
                'OT': first_elem(df[' .1'][index]),
                'Attendance': first_elem(df['Attend.'][index], 'int'),
                'Arena': first_elem(df['Arena'][index]),
                'Playoffs': playoffs,
                'Series': series
            }
            new_rows.append(new_row)
        schedule = pd.concat([schedule, pd.DataFrame(new_rows)], ignore_index=True)
    schedule = schedule.sort_values(by='Date', ascending=False)
    schedule.to_csv('schedule.csv', index=False)


# check_integrity()
get_schedule()

#get_playoffs()
merge_schedule()
