import pandas as pd

from brws.endpoints.types_ import Leagues
from brws.library.errors import InvalidTableName


def get_leagues(year):
    if 1947 <= year <= 1949:
        return [Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA]

    if 1968 <= year <= 1976:
        return [Leagues.NATIONAL_BASKETBALL_ASSOCIATION, Leagues.AMERICAN_BASKETBALL_ASSOCIATION]

    return [Leagues.NATIONAL_BASKETBALL_ASSOCIATION]

# For boxscores
def data_from_table_name(table_name):
    parts = table_name.split('-')

    if len(parts) != 4:
        raise InvalidTableName(table_name)

    team = parts[1]
    period = parts[2]
    type_ = parts [3]

    return team, period, type_

# For Schedule
def data_from_file_name(file):
    parts = file.split('-')

    league = parts[0]
    year = int(parts[1])
    season = f'{year - 1}-{year}'

    return league, season

def get_date(date):
    # month=11&day=1&year=1991 -> [month=11, day=1, year=1991]
    string_date = date.split('?')[1].split('&')
    month = int(string_date[0].split('=')[1])
    day = int(string_date[1].split('=')[1])
    year = int(string_date[2].split('=')[1])
    date = pd.to_datetime(f'{year}-{month}-{day}', format='%Y-%m-%d')
    return date


def get_team(team):
    string_team = team.split('/')
    team = string_team[2]
    return team


def get_reference(reference, reference_type='game/team'):
    if reference == '' or reference is None:
        return None
    string_reference = reference.replace('.', '/').split('/')
    index = 2 if reference_type=='game/team' else 3
    print(string_reference)
    game_reference = string_reference[index]
    return game_reference
