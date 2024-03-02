from brws.library.base_enum import CustomEnum


class LeaguesTables(CustomEnum):
    SCHEDULE = 'schedule'
    INDEX = 'stats'
    COACHES = 'coaches'
    LEADERS = 'div_leaders'

class PlayerStatsTables(CustomEnum):
    TOTALS = 'totals_stats'
    PER_GAME = 'per_game_stats'
    PER_36_MIN = 'per_minute_stats'
    PER_100_POSS = 'per_poss_stats'
    ADVANCED = 'advanced_stats'
    PLAY_BY_PLAY = 'pbp_stats'
    SHOOTING = 'shooting_stats'
    ADJUSTED_SHOOTING = 'adj-shooting'

class RookiesTables(CustomEnum):
    CAREER = 'rookies'
    ROOKIE_SEASON = 'rookies'

class StandingsTables(CustomEnum):
    EASTERN_DIVISION = 'divs_standings_E'
    WESTERN_DIVISION = 'divs_standings_W'
    DIVISION = 'divs_standings_'
    EASTERN_CONFERENCE = 'confs_standings_E'
    WESTERN_CONFERENCE = 'confs_standings_W'
    EXPANDED_STANDINGS = 'expanded_standings'
    TEAM_VS_TEAM = 'team_vs_team'
