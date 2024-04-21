import pandas as pd


from action_utils import PATH, SEASON_END_YEAR, SEASON, LEAGUE, get_yesterdays_games
from brws.endpoints.Boxscores.ShotChart import ShotChart


def get_shot_charts(season_end_year):

    games, yesterdays_date = get_yesterdays_games(season_end_year)

    if len(games) == 0:
        return

    shot_chart_file_path = f'{PATH}/shot_chart.csv'
    shot_chart = pd.read_csv(shot_chart_file_path)

    for index in games.index:
        game_reference = games['Game Reference'][index]
        print(game_reference)

        shots = ShotChart(game_reference, load=True)
        tables = shots.get_tables()

        for table in tables:
            shots_by_team = shots.get_table(table).copy()
            shots_by_team['Game Reference'] = game_reference
            shots_by_team['Season'] = SEASON
            shots_by_team['League'] = LEAGUE
            shots_by_team['Date'] = yesterdays_date

            shot_chart = pd.concat([shots_by_team, shot_chart], ignore_index=True)

    # Remove duplicate rows
    shot_chart = shot_chart.drop_duplicates()
    shot_chart.to_csv(shot_chart_file_path, index=False)


if __name__ == '__main__':
    get_shot_charts(SEASON_END_YEAR)