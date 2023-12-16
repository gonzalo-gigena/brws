from data_types import PlayerStatsTables,LeaguesTables, StandingsTables


TABLE_HEADERS = {}

TABLE_HEADERS[LeaguesTables.INDEX] = ['thead']
TABLE_HEADERS[LeaguesTables.SCHEDULE] = ['thead']
TABLE_HEADERS[LeaguesTables.COACHES] =  ['thead']

TABLE_HEADERS[StandingsTables.EASTERN_CONFERENCE] = []
TABLE_HEADERS[StandingsTables.WESTERN_CONFERENCE] = []
TABLE_HEADERS[StandingsTables.EXPANDED_STANDINGS] = ['over_header']
TABLE_HEADERS[StandingsTables.TEAM_VS_TEAM] = []

TABLE_HEADERS[PlayerStatsTables.TOTALS] = ['thead']
TABLE_HEADERS[PlayerStatsTables.PER_GAME] = ['thead']
TABLE_HEADERS[PlayerStatsTables.PER_36_MIN] =  ['thead']
TABLE_HEADERS[PlayerStatsTables.PER_100_POSS] =  ['thead']
TABLE_HEADERS[PlayerStatsTables.ADVANCED] = ['thead']
TABLE_HEADERS[PlayerStatsTables.PLAY_BY_PLAY] = ['over_header', 'thead']
TABLE_HEADERS[PlayerStatsTables.SHOOTING] = ['over_header', 'thead']
TABLE_HEADERS[PlayerStatsTables.ADJUSTED_SHOOTING] = ['over_header', 'thead', 'over_header thead', 'blank_table partial_table']



TEAM_TABLE_NAME_TO_ID = {
    'roster':'roster',
    #'injury_report':'injuries',
    'team_and_opponent_stats': 'team_and_opponent',
    'per_game':'per_game',
    'totals':'totals',
    'per_36_minute':'per_minute',
    'per_100_poss': 'per_poss',
    'advanced':'advanced',
    'adjusted_shooting':'adj_shooting',
    'shooting':'shooting',
    'play_by_play': 'pbp',
    'salaries': 'salaries2'
}

TEAM_TABLES_WITH_PLAYOFFS = [
    'per_game',
    'totals',
    'per_36_minute',
    'per_100_poss',
    'advanced',
    'shooting',
    'play_by_play'
]

PLAYER_STATS_TABLE_ID_TO_URL = {}
PLAYER_STATS_TABLE_ID_TO_URL [PlayerStatsTables.TOTALS] = 'totals' 
PLAYER_STATS_TABLE_ID_TO_URL [PlayerStatsTables.PER_GAME] = 'per_game' 
PLAYER_STATS_TABLE_ID_TO_URL [PlayerStatsTables.PER_36_MIN] = 'per_minute' 
PLAYER_STATS_TABLE_ID_TO_URL [PlayerStatsTables.PER_100_POSS] = 'per_poss' 
PLAYER_STATS_TABLE_ID_TO_URL [PlayerStatsTables.ADVANCED] = 'advanced' 
PLAYER_STATS_TABLE_ID_TO_URL [PlayerStatsTables.PLAY_BY_PLAY] = 'play-by-play' 
PLAYER_STATS_TABLE_ID_TO_URL [PlayerStatsTables.SHOOTING] = 'shooting' 
PLAYER_STATS_TABLE_ID_TO_URL [PlayerStatsTables.ADJUSTED_SHOOTING] = 'adj_shooting'