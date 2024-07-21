import pandas as pd

from action_utils import LEAGUE, PATH, SEASON, SEASON_END_YEAR, get_playoffs_by_year, get_yesterdays_games, read_csv_or_create
from brws.endpoints.Boxscores.Stats import Stats

def new_schedule_row(row, yesterdays_date, game_reference, score, playoffs, series):
    home_record = score[1] if score else None
    away_record = score[0] if score else None
    return {
        'League': LEAGUE,
        'Season': SEASON,
        'Date': yesterdays_date,
        'Start (ET)': row['Start (ET)'],
        'Visitor': row['Visitor'],
        'Visitor PTS': row['Visitor PTS'],
        'Visitor Record': away_record,
        'Home': row['Home'],
        'Home PTS': row['Home PTS'],
        'Home Record': home_record,
        'Game Reference': game_reference,
        'OT': row['OT'],
        'Attendance': row['Attendance'],
        'Arena': row['Arena'],
        'Playoffs': playoffs,
        'Series': series
    }

def get_schedule_and_boxscores(season_end_year):
    basic_file_path = f'{PATH}/boxscores_by_year/{LEAGUE}_{SEASON}_basic.csv'
    advanced_file_path = f'{PATH}/boxscores_by_year/{LEAGUE}_{SEASON}_advanced.csv'
    schedule_file_path = f'{PATH}/schedule.csv'

    games, yesterdays_date = get_yesterdays_games(season_end_year)

    if len(games) == 0:
        return

    df_playoffs = get_playoffs_by_year(season_end_year)
    playoffs_games = set(df_playoffs['Game Reference'].values)

    games_basic = read_csv_or_create(basic_file_path)
    games_advanced = read_csv_or_create(advanced_file_path)

    schedule = pd.read_csv(schedule_file_path)
    schedule_rows = []
    for index in games.index:
        game_reference = games['Game Reference'][index]
        print(game_reference)
        stats = Stats(game_reference, load=True)

        playoffs, series = False, None
        if game_reference in playoffs_games:
            playoffs = True
            series = df_playoffs.loc[df_playoffs['Game Reference'] == game_reference, 'Series'].values[0]
        
        schedule_rows.append(
            new_schedule_row(
                games.iloc[index],
                yesterdays_date,
                game_reference,
                stats.get_table('scores'),
                playoffs,
                series
            )
        )

        # Basic and Advanced Stats
        games_basic = pd.concat([stats.get_table('basic'), games_basic], ignore_index=True)        
        games_advanced = pd.concat([stats.get_table('advanced'), games_advanced], ignore_index=True)

    schedule = pd.concat([pd.DataFrame(schedule_rows), schedule], ignore_index=True)

    # Remove duplicate rows
    schedule = schedule.drop_duplicates()
    games_basic = games_basic.drop_duplicates()
    games_advanced = games_advanced.drop_duplicates()

    schedule = schedule.sort_values(by='Date', ascending=False)

    schedule.to_csv(schedule_file_path, index=False)
    games_basic.to_csv(basic_file_path, index=False)
    games_advanced.to_csv(advanced_file_path, index=False)

if __name__ == '__main__':
    get_schedule_and_boxscores(SEASON_END_YEAR)
