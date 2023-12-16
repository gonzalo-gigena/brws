from data_types import PlayerStatsTables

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