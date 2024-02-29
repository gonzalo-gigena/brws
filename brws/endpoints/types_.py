from brws.library.base_enum import CustomEnum


class Leagues(CustomEnum):
    NATIONAL_BASKETBALL_ASSOCIATION = 'NBA'
    AMERICAN_BASKETBALL_ASSOCIATION = 'ABA'
    BASKETBALL_ASSOCIATION_OF_AMERICA = 'BAA'


class Team(CustomEnum):
    ATLANTA_HAWKS = 'ATL'
    BOSTON_CELTICS = 'BOS'
    BROOKLYN_NETS = 'BRK'
    CHARLOTTE_HORNETS = 'CHO'
    CHICAGO_BULLS = 'CHI'
    CLEVELAND_CAVALIERS = 'CLE'
    DALLAS_MAVERICKS = 'DAL'
    DENVER_NUGGETS = 'DEN'
    DETROIT_PISTONS = 'DET'
    GOLDEN_STATE_WARRIORS = 'GSW'
    HOUSTON_ROCKETS = 'HOU'
    INDIANA_PACERS = 'IND'
    LOS_ANGELES_CLIPPERS = 'LAC'
    LOS_ANGELES_LAKERS = 'LAL'
    MEMPHIS_GRIZZLIES = 'MEM'
    MIAMI_HEAT = 'MIA'
    MILWAUKEE_BUCKS = 'MIL'
    MINNESOTA_TIMBERWOLVES = 'MIN'
    NEW_ORLEANS_PELICANS = 'NOP'
    NEW_YORK_KNICKS = 'NYK'
    OKLAHOMA_CITY_THUNDER = 'OKC'
    ORLANDO_MAGIC = 'ORL'
    PHILADELPHIA_76ERS = 'PHI'
    PHOENIX_SUNS = 'PHO'
    PORTLAND_TRAIL_BLAZERS = 'POR'
    SACRAMENTO_KINGS = 'SAC'
    SAN_ANTONIO_SPURS = 'SAS'
    TORONTO_RAPTORS = 'TOR'
    UTAH_JAZZ = 'UTA'
    WASHINGTON_WIZARDS = 'WAS'

    # DEPRECATED TEAMS
    KANSAS_CITY_KINGS = 'KCK'
    CHARLOTTE_BOBCATS = 'CHA'
    NEW_JERSEY_NETS = 'NJN'
    NEW_ORLEANS_HORNETS = 'NOH'
    NEW_ORLEANS_OKLAHOMA_CITY_HORNETS = 'NOK'
    SEATTLE_SUPERSONICS = 'SEA'
    ST_LOUIS_HAWKS = 'STL'
    VANCOUVER_GRIZZLIES = 'VAN'
    WASHINGTON_BULLETS = 'WSB'


# Table name to id
class StatsTables(CustomEnum):
    ROSTER = 'roster'
    INJURY = 'injuries'
    TEAM_AND_OPPONENT_STATS = 'team_and_opponent'
    TEAM_MISC = 'team_misc'
    PER_GAME = 'per_game'
    TOTALS = 'totals'
    PER_36_MINUTE = 'per_minute'
    PER_100_POSS = 'per_poss'
    ADVANCED = 'advanced'
    ADJUSTED_SHOOTING = 'adj_shooting'
    SHOOTING = 'shooting'
    PLAY_BY_PLAY = 'pbp'
    SALARIES = 'salaries2'
    PER_GAME_PLAYOFFS = 'playoffs_per_game'
    TOTALS_PLAYOFFS = 'playoffs_totals'
    PER_36_MINUTE_PLAYOFFS = 'playoffs_per_minute'
    PER_100_POSS_PLAYOFFS = 'playoffs_per_poss'
    ADVANCED_PLAYOFFS = 'playoffs_advanced'
    SHOOTING_PLAYOFFS = 'playoffs_shooting'
    PLAY_BY_PLAY_PLAYOFFS = 'playoffs_pbp'


class LeaguesTables(CustomEnum):
    SCHEDULE = 'schedule'
    INDEX = 'stats'
    COACHES = 'coaches'
    LEADERS = 'div_leaders'

class LeaguesTables(CustomEnum):
    SCHEDULE = 'schedule'
    INDEX = 'stats'
    COACHES = 'coaches'
    LEADERS = 'div_leaders'

class SummaryTables(CustomEnum):
    SERIES = 'all_playoffs'


class StandingsTables(CustomEnum):
    EASTERN_DIVISION = 'divs_standings_E'
    WESTERN_DIVISION = 'divs_standings_W'
    DIVISION = 'divs_standings_'
    EASTERN_CONFERENCE = 'confs_standings_E'
    WESTERN_CONFERENCE = 'confs_standings_W'
    EXPANDED_STANDINGS = 'expanded_standings'
    TEAM_VS_TEAM = 'team_vs_team'


class RookiesTables(CustomEnum):
    CAREER = 'rookies'
    ROOKIE_SEASON = 'rookies-season-stats'

class PlayerStatsTables(CustomEnum):
    TOTALS = 'totals_stats'
    PER_GAME = 'per_game_stats'
    PER_36_MIN = 'per_minute_stats'
    PER_100_POSS = 'per_poss_stats'
    ADVANCED = 'advanced_stats'
    PLAY_BY_PLAY = 'pbp_stats'
    SHOOTING = 'shooting_stats'
    ADJUSTED_SHOOTING = 'adj_shooting'


class GameTables(CustomEnum):
    LINE_SCORE = 'line_score'
    FOUR_FACTORS = 'four_factors'
    BASIC = 'basic'
    ADVANCED = 'advanced'


class Location(CustomEnum):
    HOME = 'home'
    AWAY = 'away'


class PeriodType(CustomEnum):
    GAME = 'game'
    Q1 = 'q1'
    Q2 = 'q2'
    H1 = 'h1'
    Q3 = 'q3'
    Q4 = 'q4'
    H2 = 'h2'
    OT = 'ot\d+'


class TeamYByYStatsTables(CustomEnum):
    TEAM_STATS = 'stats_basic_'
    STATS_PER_GAME = 'stats_per_game_'
    OPPONENT_STATS = 'opp_stats_basic_'
    OPPONENT_STATS_PER_GAME = 'opp_stats_per_game_'

class TeamFranchisesTables(CustomEnum):
    active = 'teams_active'
    defunct = 'teams_defunct'

class YByYStatsTypes(CustomEnum):
    BASIC = 'totals'
    RANKS = 'ranks'
    YEAR_OVER_YEAR = 'yr_yr'


class PeopleTables(CustomEnum):
    PLAYERS = 'franchise_register'
    COACHES = 'coaches'
    EXECUTIVES = 'executives'

class HonorsTable(CustomEnum):
    HALL_OF_FAME = 'hof'
    ALL_STAR = 'all_star'

class LeadersTable(CustomEnum):
    SEASON_LEADERS = 'leaders_season'
    CAREER_LEADERS = 'leaders_career'

class TeamTable(CustomEnum):
    Draft = 'draft'
    HEAD_2_HEAD = 'head2head'
    YBYSTATS = 'stats'
    LEADERS = 'div_leaders'
    HONORS = 'div_leaderboard'


class PlayersTable(CustomEnum):
    PER_GAME = 'per_game'
    PER_GAME_PLAYOFFS = 'playoffs_per_game'
    HIGHLIGHTS = 'stathead_insights'
    TOTALS = 'totals'
    TOTALS_PLAYOFFS = 'playoffs_totals'
    PER_36_MINUTE = 'per_minute'
    PER_36_MINUTE_PLAYOFFS = 'playoffs_per_minute'
    PER_100_POSS = 'per_poss'
    PER_100_POSS_PLAYOFFS = 'playoffs_per_poss'
    ADVANCED = 'advanced'
    ADVANCED_PLAYOFFS = 'playoffs_advanced'
    ADJUSTED_SHOOTING = 'adj_shooting'
    PLAY_BY_PLAY = 'pbp'
    PLAY_BY_PLAY_PLAYOFFS = 'playoffs_pbp'
    SHOOTING = 'shooting'
    SHOOTING_PLAYOFFS = 'playoffs_shooting'
    GAME_HIGHS = 'highs-reg-season'
    GAME_HIGHS_PLAYOFFS = 'highs-playoffs'
    PLAYOFFS_SERIES = 'playoffs-series'
    ALL_STAR = 'all_star'
    COLLEGE = 'all_college_stats'
    SIMILARITY_SCORE = 'sims-thru'
    SIMILARITY_SCORE_CAREER = 'sims-career'
    SALARY = 'all_salaries'
