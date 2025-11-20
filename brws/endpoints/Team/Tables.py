from brws.endpoints.types_ import Table


class TeamTables(Table):
  Draft = 'draft'
  HEAD_2_HEAD = 'head2head'
  YBYSTATS = 'stats'


class TeamYByYStatsTables(Table):
  TEAM_STATS = 'stats_basic_'
  STATS_PER_GAME = 'stats_per_game_'
  OPPONENT_STATS = 'opp_stats_basic_'
  OPPONENT_STATS_PER_GAME = 'opp_stats_per_game_'


class YByYStatsTypes(Table):
  BASIC = 'totals'
  RANKS = 'ranks'
  YEAR_OVER_YEAR = 'yr_yr'


class StatsTables(Table):
  ROSTER = 'roster'
  INJURY = 'injuries'
  TEAM_AND_OPPONENT_STATS = 'team_and_opponent'
  TEAM_MISC = 'team_misc'
  PER_GAME = 'per_game'
  TOTALS = 'totals'
  PER_36_MINUTE = 'per_minute'
  PER_POSS = 'per_poss'
  ADVANCED = 'advanced'
  ADJUSTED_SHOOTING = 'adj_shooting'
  SHOOTING = 'shooting'
  PLAY_BY_PLAY = 'pbp'
  SALARIES = 'salaries2'
  PER_GAME_PLAYOFFS = 'playoffs_per_game'
  TOTALS_PLAYOFFS = 'playoffs_totals'
  PER_36_MINUTE_PLAYOFFS = 'playoffs_per_minute'
  PER_POSS_PLAYOFFS = 'playoffs_per_poss'
  ADVANCED_PLAYOFFS = 'playoffs_advanced'
  SHOOTING_PLAYOFFS = 'playoffs_shooting'
  PLAY_BY_PLAY_PLAYOFFS = 'playoffs_pbp'


class PeopleTables(Table):
  PLAYERS = 'franchise_register'
  COACHES = 'coaches'
  EXECUTIVES = 'executives'


class LeadersTable(Table):
  SEASON_LEADERS = 'div_leaders'
  CAREER_LEADERS = 'div_leaders'


class HonorsTable(Table):
  HALL_OF_FAME = 'div_leaderboard'
  ALL_STAR = 'div_leaderboard'


class TeamFranchisesTables(Table):
  active = 'teams_active'
  defunct = 'teams_defunct'
