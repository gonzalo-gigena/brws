import pandas as pd

from action_utils import LEAGUE, PATH, SEASON, SEASON_END_YEAR, get_playoffs_by_year, get_yesterdays_games
from brws.endpoints.Boxscores.Stats import Stats
from brws.endpoints.Boxscores.Columns import BOXSCORES_BASIC_COL, BOXSCORES_ADVANCED_COL
from brws.library.errors import InvalidTableName
from brws.library.utils import data_from_table_name, get_reference


def get_basic_and_advanced_stats(game, game_reference):
    basic_rows = []
    advanced_rows = []

    tables = game.get_tables()
    for table_name in tables:
        if table_name in ['line_score', 'four_factors', 'scores', 'filters']:
            continue
        table = game.get_table(table_name)
        team, period, type_ = data_from_table_name(table_name)

        rows = []
        row_columns = BOXSCORES_BASIC_COL if type_ == 'basic' else BOXSCORES_ADVANCED_COL
        table_columns = table.columns

        for index in table.index:
            # Old games have a column named Players instead of starters
            player_col = 'Starters' if 'Starters' in table_columns else 'Player'
            starter = index < 5
            if player_col == 'Player':
                starter = None

            player_name = table[player_col][index][0]
            player_reference = get_reference(table[player_col][index][1], 'player')
            minutes_played = table['MP'][index][0]

            new_row = {
                'Player Name': player_name,
                'Player Reference': player_reference,
                'Game Reference': game_reference,
                'Team': team,
                'Period': period,
                'Starter': starter,
                'MP': minutes_played
            }

            for column in row_columns:
                new_row[column] = None if column not in table_columns else table[column][index][0]
            rows.append(new_row)
        if type_ == 'basic':
            basic_rows = basic_rows + rows
        else:
            advanced_rows = advanced_rows + rows
    return basic_rows, advanced_rows

def get_schedule_and_boxscores(season_end_year):
    games, yesterdays_date = get_yesterdays_games(season_end_year)

    if len(games) == 0:
        return

    df_playoffs = get_playoffs_by_year(season_end_year)
    playoffs_games = set(df_playoffs['Game Reference'].values)


    basic_file_path = f'{PATH}/boxscores_by_year/{LEAGUE}_{SEASON}_basic.csv'
    advanced_file_path = f'{PATH}/boxscores_by_year/{LEAGUE}_{SEASON}_advanced.csv'
    schedule_file_path = f'{PATH}/schedule.csv'

    games_basic = pd.read_csv(basic_file_path)
    games_advanced = pd.read_csv(advanced_file_path)

    schedule = pd.read_csv(schedule_file_path)
    new_rows = []
    for index in games.index:
        game_reference = games['Game Reference'][index]
        print(game_reference)
        game = Stats(game_reference, load=True)

        playoffs = False
        series = None
        if game_reference in playoffs_games:
            playoffs = True
            series = df_playoffs.loc[df_playoffs['Game Reference'] == game_reference, 'Series'].values[0]

        home_record = None
        away_record = None
        try:
            score = game.get_table('scores')
            home_record = score[1]
            away_record = score[0]
        except InvalidTableName as e:
            print(e)

        # New Schedule rows
        new_row = {
            'League': LEAGUE,
            'Season': SEASON,
            'Date': yesterdays_date,
            'Start (ET)': games['Start (ET)'][index],
            'Visitor': games['Visitor'][index],
            'Visitor PTS': games['Visitor PTS'][index],
            'Visitor Record': away_record,
            'Home': games['Home'][index],
            'Home PTS': games['Home PTS'][index],
            'Home Record': home_record,
            'Game Reference': game_reference,
            'OT': games['OT'][index],
            'Attendance': games['Attendance'][index],
            'Arena': games['Arena'][index],
            'Playoffs': playoffs,
            'Series': series
        }
        new_rows.append(new_row)

        # Basic and Advanced Stats
        basic, advanced = get_basic_and_advanced_stats(game, game_reference)

        if basic:
            new_rows_df = pd.DataFrame(basic, columns=games_basic.columns)
            games_basic = pd.concat([new_rows_df, games_basic], ignore_index=True)
        if advanced:
            new_rows_df = pd.DataFrame(advanced, columns=games_advanced.columns)
            games_advanced = pd.concat([new_rows_df, games_advanced], ignore_index=True)

    new_rows_df = pd.DataFrame(new_rows, columns=schedule.columns)
    schedule = pd.concat([new_rows_df, schedule], ignore_index=True)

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