from brs.endpoints.types_ import Leagues
from brs.library.errors import InvalidTableName


def get_leagues(year):
    if 1947 <= year <= 1949:
        return [Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA]
    elif 1968 <= year <= 1976:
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