import os
import re
from time import sleep
import pandas as pd

from brs.endpoints.Boxscores.Stats import GameStats
from brs.endpoints.League.ScheduleByMonth import ScheduleByMonth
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


def check_integrity():
    num_requests = 0
    for year in range(1947, 2025):
        my_leagues = []
        if 1947 <= year <= 1949:
            my_leagues = [Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA]
        elif 1968 <= year <= 1976:
            my_leagues = [Leagues.NATIONAL_BASKETBALL_ASSOCIATION, Leagues.AMERICAN_BASKETBALL_ASSOCIATION]
        else:
            my_leagues = [Leagues.NATIONAL_BASKETBALL_ASSOCIATION]
        for league in my_leagues:
            num_requests = req(num_requests)
            schedule = ScheduleByMonth(league, year)
            months = schedule.get_months()

            for month in months:
                path = f'schedule_by_month/{league}-{year}-{month}.csv'

                if not os.path.exists(path):
                    print(f'No schedule for {league}-{year}-{month}.csv')


def all_games():
    num_requests = 0
    for year in range(1947, 2025):
        my_leagues = []
        if 1947 <= year <= 1949:
            my_leagues = [Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA]
        elif 1968 <= year <= 1976:
            my_leagues = [Leagues.NATIONAL_BASKETBALL_ASSOCIATION, Leagues.AMERICAN_BASKETBALL_ASSOCIATION]
        else:
            my_leagues = [Leagues.NATIONAL_BASKETBALL_ASSOCIATION]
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


def get_games_data():
    num_requests = 0
    files = os.listdir('./schedule_by_month')
    files.sort(reverse=True)

    # Print the list of files
    for file in files:
        print(file)
        df = pd.read_csv('./schedule_by_month/' + file)
        rows = df[' ']  # Boxscore column
        for row in rows:
            try:
                # Define a regular expression pattern to match the desired substring
                pattern = r'/boxscores/(\d+[^\.]+)\.html'

                # Use re.search to find the match
                match = re.search(pattern, row)
                full_match = match.group(1)  # Get the full match from the first capturing group
                game_reference = re.search(r'(\d+[^\.]+)', full_match)[0]
                path = './games/' + game_reference + '.csv'
                if not os.path.exists(path):
                    num_requests = req(num_requests)
                    GameStats(game_reference)
                    with open(path, 'w') as file:
                        pass
            except Exception as e:
                print(e)


# all_games()
# calculate_time()
# check_integrity()
get_games_data()
