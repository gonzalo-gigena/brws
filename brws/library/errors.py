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

class InvalidMonth(Exception):
    def __init__(self, month):
        message = f'Month {month} is invalid'
        super().__init__(message)

class EmptyContent(Exception):
    def __init__(self, load):
        s = 'load' if load else 'save'
        message = f'No content to {s}'
        super().__init__(message)
