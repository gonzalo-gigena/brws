from data_types import PlayerStatsTables,LeaguesTables, StandingsTables, TeamTables, GameTables

TABLE_HEADERS = {}

TABLE_HEADERS[TeamTables.TEAM_MISC] = ['over_header'] 
TABLE_HEADERS[TeamTables.ADJUSTED_SHOOTING] = ['over_header'] 
TABLE_HEADERS[TeamTables.SHOOTING] = ['over_header'] 
TABLE_HEADERS[TeamTables.PLAY_BY_PLAY] = ['over_header'] 
#Playoffs
TABLE_HEADERS[TeamTables.SHOOTING_PLAYOFFS] = ['over_header'] 
TABLE_HEADERS[TeamTables.PLAY_BY_PLAY_PLAYOFFS] = ['over_header'] 

TABLE_HEADERS[LeaguesTables.INDEX] = ['thead']
TABLE_HEADERS[LeaguesTables.SCHEDULE] = ['thead']
TABLE_HEADERS[LeaguesTables.COACHES] =  ['thead']

TABLE_HEADERS[StandingsTables.EXPANDED_STANDINGS] = ['over_header']
TABLE_HEADERS[PlayerStatsTables.TOTALS] = ['thead']
TABLE_HEADERS[PlayerStatsTables.PER_GAME] = ['thead']
TABLE_HEADERS[PlayerStatsTables.PER_36_MIN] =  ['thead']
TABLE_HEADERS[PlayerStatsTables.PER_100_POSS] =  ['thead']
TABLE_HEADERS[PlayerStatsTables.ADVANCED] = ['thead']
TABLE_HEADERS[PlayerStatsTables.PLAY_BY_PLAY] = ['over_header', 'thead']
TABLE_HEADERS[PlayerStatsTables.SHOOTING] = ['over_header', 'thead']
TABLE_HEADERS[PlayerStatsTables.ADJUSTED_SHOOTING] = ['over_header', 'thead', 'over_header thead', 'blank_table partial_table']

TABLE_HEADERS[GameTables.LINE_SCORE] = ['over_header']
TABLE_HEADERS[GameTables.FOUR_FACTORS] = ['over_header']

TABLE_HEADERS[GameTables.LINE_SCORE] = ['over_header']
TABLE_HEADERS[GameTables.FOUR_FACTORS] = ['over_header']
TABLE_HEADERS[GameTables.BASIC] = ['over_header', 'thead']
TABLE_HEADERS[GameTables.ADVANCED] = ['over_header', 'thead']

PLAYER_STATS_TABLE_ID_TO_URL = {}
PLAYER_STATS_TABLE_ID_TO_URL [PlayerStatsTables.TOTALS] = 'totals' 
PLAYER_STATS_TABLE_ID_TO_URL [PlayerStatsTables.PER_GAME] = 'per_game' 
PLAYER_STATS_TABLE_ID_TO_URL [PlayerStatsTables.PER_36_MIN] = 'per_minute' 
PLAYER_STATS_TABLE_ID_TO_URL [PlayerStatsTables.PER_100_POSS] = 'per_poss' 
PLAYER_STATS_TABLE_ID_TO_URL [PlayerStatsTables.ADVANCED] = 'advanced' 
PLAYER_STATS_TABLE_ID_TO_URL [PlayerStatsTables.PLAY_BY_PLAY] = 'play-by-play' 
PLAYER_STATS_TABLE_ID_TO_URL [PlayerStatsTables.SHOOTING] = 'shooting' 
PLAYER_STATS_TABLE_ID_TO_URL [PlayerStatsTables.ADJUSTED_SHOOTING] = 'adj_shooting'