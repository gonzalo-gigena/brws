class InvalidTeamAbbreviation(Exception):
    def __init__(self, team):
        message = "Team with abbreviation {team} is invalid".format(team=team)
        super().__init__(message)


class InvalidTableName(Exception):
    def __init__(self, table_name):
        message = "Table name {table_name} is invalid".format(table_name=table_name)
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
            )
        super().__init__(message)


class InvalidPlayerAndSeason(Exception):
    def __init__(self, player_identifier, season_end_year):
        message = "Player with identifier \"{player_identifier}\" in season ending in {season_end_year} is invalid" \
            .format(player_identifier=player_identifier, season_end_year=season_end_year)
        super().__init__(message)

class EmptyContent(Exception):
    def __init__(self, load):
        s = 'load' if load else 'save'
        message = f'No content to {s}'
        super().__init__(message)