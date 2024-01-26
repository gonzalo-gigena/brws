class InvalidSeason(Exception):
    def __init__(self, season_end_year):
        message = "Season end year of {season_end_year} is invalid".format(season_end_year=season_end_year)
        super().__init__(message)


class InvalidGameReference(Exception):
    def __init__(self, game_reference):
        message = "Game reference {game_reference} is invalid".format(game_reference=game_reference)
        super().__init__(message)


class InvalidTeamAbbreviation(Exception):
    def __init__(self, team):
        message = "Team with abbreviation {team} is invalid".format(team=team)
        super().__init__(message)


class InvalidTableName(Exception):
    def __init__(self, table_name):
        message = "Table name {table_name} is invalid".format(table_name=table_name)
        super().__init__(message)


class InvalidPeriodType(Exception):
    def __init__(self, period_type):
        message = "Period type {period_type} is invalid".format(period_type=period_type)
        super().__init__(message)


class InvalidType(Exception):
    def __init__(self, type, table):
        message = "Table {table} has no type {type}".format(
            table=table,
            type=type
        )
        super().__init__(message)


class InvalidLeague(Exception):
    def __init__(self, table):
        message = "League {table} is invalid".format(
            table=table,
            type=type
        )
        super().__init__(message)


class InvalidLocation(Exception):
    def __init__(self, location):
        message = "Location {location} is invalid".format(location=location)
        super().__init__(message)


class TableHasNoPeriodOrLocation(Exception):
    def __init__(self, table_d):
        message = "Table name {table_d} has no period type or location".format(table_d=table_d)
        super().__init__(message)


class InvalidPlayerAndSeason(Exception):
    def __init__(self, player_identifier, season_end_year):
        message = "Player with identifier \"{player_identifier}\" in season ending in {season_end_year} is invalid" \
            .format(player_identifier=player_identifier, season_end_year=season_end_year)
        super().__init__(message)


class InvalidMonth(Exception):
    def __init__(self, month):
        message = "Month {month} is invalid".format(month=month)
        super().__init__(message)

class EmptyContent(Exception):
    def __init__(self, load):
        s = 'load' if load else 'save'
        message = "No content to {s}"
        super().__init__(message)