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
