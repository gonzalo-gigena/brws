from brws.endpoints.types_ import PlayerStatsTables, TeamPeopleTables

PLAYER_STATS_TABLE_ID_TO_URL = {
    PlayerStatsTables.TOTALS.value: 'totals',
    PlayerStatsTables.PER_GAME.value: 'per_game',
    PlayerStatsTables.PER_36_MIN.value: 'per_minute',
    PlayerStatsTables.PER_100_POSS.value: 'per_poss',
    PlayerStatsTables.ADVANCED.value: 'advanced',
    PlayerStatsTables.PLAY_BY_PLAY.value: 'play-by-play',
    PlayerStatsTables.SHOOTING.value: 'shooting',
    PlayerStatsTables.ADJUSTED_SHOOTING.value: 'adj_shooting'
}

PEOPLE_TABLE_ID_TO_URL = {
    TeamPeopleTables.PLAYERS.value: 'players',
    TeamPeopleTables.COACHES.value: 'coaches',
    TeamPeopleTables.EXECUTIVES.value: 'executives',
}

BOXSCORES_COMMON_COL = [
    'Player Name',
    'Player Reference',
    'Game Reference',
    'Team',
    'Period',
    'Starter',
    'MP'
]

BOXSCORES_BASIC_COL = [
    'FG', 'FGA', 'FG%',
    '3P', '3PA', '3P%',
    'FT', 'FTA', 'FT%',
    'ORB', 'DRB', 'TRB',
    'AST', 'STL', 'BLK',
    'TOV', 'PF', 'PTS',
    '+/-'
]
BOXSCORES_ADVANCED_COL = [
    'TS%',
    'eFG%',
    '3PAr',
    'FTr',
    'ORB%',
    'DRB%',
    'TRB%',
    'AST%',
    'STL%',
    'BLK%',
    'TOV%',
    'USG%',
    'ORtg',
    'DRtg',
    'BPM'
]

SCHEDULE_COL = [
    'League',
    'Season',
    'Date',
    'Start (ET)',
    'Visitor',
    'Visitor PTS',
    'Visitor Record',
    'Home',
    'Home PTS',
    'Home Record',
    'Game Reference',
    'OT',
    'Attendance',
    'Arena'
]

REMOVE_DEFAULT = [
    ('tr', {'class': 'thead'}),
    ('tr', {'class': 'over_header'}),
    ('tr', {'class': 'blank_table partial_table'}),
    ('tr', {'class': 'over_header thead'}),
    ('tfoot', None),
]

INDEX_COL = [
    'Season',
    'Lg',
    'Champion',
    'MVP',
    'Rookie of the Year',
    'Points',
    'Rebounds',
    'Assists',
    'Win Shares'
]

COACHES_COL = [
    'Coach',
    'Team',
    '',
    'Seasons with Franchise',
    'Seasons Overall',
    '',
    'Current Regular Season G',
    'Current Regular Season W',
    'Current Regular Season L',
    'Regular Season With Franchise G',
    'Regular Season With Franchise W',
    'Regular Season With Franchise L',
    'Regular Season Career G',
    'Regular Season Career W',
    'Regular Season Career L',
    'Regular Season Career W%',
    '',
    'Playoffs Current Season G',
    'Playoffs Current Season W',
    'Playoffs Current Season L',
    'Playoffs with Franchise G',
    'Playoffs with Franchise W',
    'Playoffs with Franchise L',
    'Playoffs Career G',
    'Playoffs Career w',
    'Playoffs Career L',
]

SCHEDULE_BY_MONTH_COL = [
    'Date',
    'Start (ET)',
    'Visitor',
    'Visitor PTS',
    'Home',
    'Home PTS',
    'Game Reference',
    'OT',
    'Attendance',
    'Arena',
    'Notes'
]

ROOKIES_COL = [
    'Rk',
    'Player',
    'Debut',
    'Age',
    'Yrs',
    'G',
    'MP',
    'FG',
    'FGA',
    '3P',
    '3PA',
    'FT',
    'FTA',
    'ORB',
    'TRB',
    'AST',
    'STL',
    'BLK',
    'TOV',
    'PF',
    'PTS',
    'FG%',
    '3P%',
    'FT%',
    'PER GAME MP',
    'PER GAME  PTS',
    'PER GAME TRB',
    'PER GAME AST',
    'PER GAME STL',
    'PER GAME BLK',
]
