import pandas as pd

from action_utils import LEAGUE, PATH, SEASON, SEASON_END_YEAR, get_playoffs_by_year, get_yesterdays_games
from brws.endpoints.Boxscores.Stats import Stats
from brws.library.errors import InvalidTableName

def retrieve_rows(table):
    rows = []
    for index in table.index:
        row = table.iloc[index]
        rows.append(row.to_dict())
    return rows

def get_basic_and_advanced_stats(game):
    basic_rows = retrieve_rows(game.get_table('basic'))
    advanced_rows = retrieve_rows(game.get_table('advanced'))
    return basic_rows, advanced_rows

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

    games_basic = pd.read_csv(basic_file_path)
    games_advanced = pd.read_csv(advanced_file_path)

    schedule = pd.read_csv(schedule_file_path)
    schedule_rows = []
    for index in games.index:
        game_reference = games['Game Reference'][index]
        print(game_reference)
        game = Stats(game_reference, load=True)

        playoffs, series = False, None
        if game_reference in playoffs_games:
            playoffs = True
            series = df_playoffs.loc[df_playoffs['Game Reference'] == game_reference, 'Series'].values[0]
        
        schedule_rows.append(
            new_schedule_row(
                game.iloc[index],
                yesterdays_date,
                game_reference,
                game.get_table('scores'),
                playoffs,
                series
            )
        )

        # Basic and Advanced Stats
        basic, advanced = get_basic_and_advanced_stats(game)

        games_basic = pd.concat([pd.DataFrame(basic), games_basic], ignore_index=True)        
        games_advanced = pd.concat([pd.DataFrame(advanced), games_advanced], ignore_index=True)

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
