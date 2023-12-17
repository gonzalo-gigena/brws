class InvalidDate(Exception):
    def __init__(self, day, month, year):
        message = "Date with year set to {year}, month set to {month}, and day set to {day} is invalid"\
            .format(
                year=year,
                month=month,
                day=day,
            )
        super().__init__(message)

class InvalidSeason(Exception):
    def __init__(self, season_end_year):
        message = "Season end year of {season_end_year} is invalid".format(season_end_year=season_end_year)
        super().__init__(message)

class InvalidGameReference(Exception):
    def __init__(self, game_reference):
        message = "Game reference {game_reference} is invalid".format(game_reference=game_reference)
        super().__init__(message)

class InvalidTeamAbbrebiation(Exception):
    def __init__(self, team):
        message = "Team with abbreviation {team} is invalid".format(team=team)
        super().__init__(message)

class InvalidTableName(Exception):
    def __init__(self, table_name):
        message = "Table name {table_name} is invalid".format(table_name=table_name)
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