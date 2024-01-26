class InvalidSeason(Exception):
    def __init__(self, season_end_year):
        message = f'Season end year of {season_end_year} is invalid'
        super().__init__(message)


class InvalidGameReference(Exception):
    def __init__(self, game_reference):
        message = f'Game reference {game_reference} is invalid'
        super().__init__(message)


class InvalidTeamAbbreviation(Exception):
    def __init__(self, team):
        message = f'Team with abbreviation {team} is invalid'
        super().__init__(message)


class InvalidTableName(Exception):
    def __init__(self, table_name):
        message = f'Table name {table_name} is invalid'
        super().__init__(message)


class InvalidPeriodType(Exception):
    def __init__(self, period_type):
        message = f'Period type {period_type} is invalid'
        super().__init__(message)


class InvalidType(Exception):
    def __init__(self, type_, table):
        message = f'Table {table} has no type {type_}'
        super().__init__(message)


class InvalidLeague(Exception):
    def __init__(self, table):
        message = f'League {table} is invalid'
        super().__init__(message)


class InvalidLocation(Exception):
    def __init__(self, location):
        message = f'Location {location} is invalid'
        super().__init__(message)


class TableHasNoPeriodOrLocation(Exception):
    def __init__(self, table_d):
        message = f'Table name {table_d} has no period type or location'
        super().__init__(message)


class InvalidPlayerAndSeason(Exception):
    def __init__(self, player_identifier, season_end_year):
        message = f'Player with identifier \'{player_identifier}\' in season ending in {season_end_year} is invalid'
        super().__init__(message)


class InvalidMonth(Exception):
    def __init__(self, month):
        message = f'Month {month} is invalid'
        super().__init__(message)

class EmptyContent(Exception):
    def __init__(self, load):
        s = 'load' if load else 'save'
        message = f'No content to {s}'
        super().__init__(message)
