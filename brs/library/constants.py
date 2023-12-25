from brs.endpoints.types_ import PlayerStatsTables, LeaguesTables, StandingsTables, TeamTables, GameTables, \
    TeamPeopleTables

CONFIG = {}
TEAM_CONFIG = {
    TeamTables.ROSTER.value: {
        'columns': 'No.,Player,Pos,Ht,Wt,Birth Date,Nationality,Exp,College',
        'headers': [],
        'drop': '',
        'extract_links': None
    },
    TeamTables.INJURY.value: {
        'columns': 'Player,Team,Update,Description',
        'headers': [],
        'drop': '',
        'extract_links': None
    },
    TeamTables.TEAM_AND_OPPONENT_STATS.value: {
        'columns': '-,G,MP,FG,FGA,FG%,3P,3PA,3P%,2P,2PA,2P%,FT,FTA,FT%,ORB,DRB,TRB,AST,STL,BLK,TOV,PF,PTS',
        'headers': [],
        'drop': '',
        'extract_links': None
    },
    TeamTables.TEAM_MISC.value: {
        'columns': '-,W,L,PW,PL,MOV,SOS,SRS,ORtg,DRtg,Pace,FTr,3PAr,eFG%,TOV%,ORB%,FT/FGA,eFG%,TOV%,DRB%,FT/FGA,Arena,Attendance',
        'headers': ['over_header'],
        'drop': '',
        'extract_links': None
    },
    TeamTables.PER_GAME.value: {
        'columns': 'Rk,Player,Age,G,GS,MP,FG,FGA,FG%,3P,3PA,3P%,2P,2PA,2P%,eFG%,FT,FTA,FT%,ORB,DRB,TRB,AST,STL,BLK,TOV,PF,PTS',
        'headers': [],
        'drop': '',
        'extract_links': None
    },
    TeamTables.TOTALS.value: {
        'columns': 'Rk,Player,Age,G,GS,MP,FG,FGA,FG%,3P,3PA,3P%,2P,2PA,2P%,eFG%,FT,FTA,FT%,ORB,DRB,TRB,AST,STL,BLK,TOV,PF,PTS',
        'headers': [],
        'drop': '',
        'extract_links': None
    },
    TeamTables.PER_36_MINUTE.value: {
        'columns': 'Rk,Player,Age,G,GS,MP,FG,FGA,FG%,3P,3PA,3P%,2P,2PA,2P%,FT,FTA,FT%,ORB,DRB,TRB,AST,STL,BLK,TOV,PF,PTS',
        'headers': [],
        'drop': '',
        'extract_links': None
    },
    TeamTables.PER_100_POSS.value: {
        'columns': 'Rk,Player,Age,G,GS,MP,FG,FGA,FG%,3P,3PA,3P%,2P,2PA,2P%,FT,FTA,FT%,ORB,DRB,TRB,AST,STL,BLK,TOV,PF,PTS,-,ORtg,DRtg',
        'headers': [],
        'drop': '',
        'extract_links': None
    },
    TeamTables.ADVANCED.value: {
        'columns': 'Rk,Player,Age,G,MP,PER,TS%,3PAr,FTr,ORB%,DRB%,TRB%,AST%,STL%,BLK%,TOV%,USG%,-,OWS,DWS,WS,WS/48,-,OBPM,DBPM,BPM,VORP',
        'headers': [],
        'drop': '-',
        'extract_links': None
    },
    TeamTables.ADJUSTED_SHOOTING.value: {
        'columns': 'Rk,Player,Age,G,MP,-,FG,2P,3P,eFG,FT,TS,FTr,3PAr,-,FG+,2P+,3P+,eFG+,FT+,TS+,FTr+,3PAr+,-,FG Add,TS Add',
        'headers': [],
        'drop': '-',
        'extract_links': None
    },
    TeamTables.SHOOTING.value: {
        # TODO: Rename columns
        'columns': 'Rk,Player,Age,G,MP,FG%,Dist.,-,2P,0-3,3-10,10-16,16-3P,3P,-,2P,0-3,3-10,10-16,16-3P,3P,-,2P,3P,-,%FGA,#,-,%3PA,3P%,-,Att.,#',
        'headers': ['over_header'],
        'drop': '-',
        'extract_links': None
    },
    TeamTables.PLAY_BY_PLAY.value: {
        'columns': 'Rk,Player,Age,G,MP,PG%,SG%,SF%,PF%,C%,OnCourt,On-Off,BadPass,LostBall,Shoot,Off.,Shoot,Off.,PGA,And1,Blkd',
        'headers': ['over_header'],
        'drop': '',
        'extract_links': None
    },
    TeamTables.SALARIES.value: {
        'columns': 'Rk,Player,Salary',
        'headers': [],
        'drop': '',
        'extract_links': None
    },
    TeamTables.PER_GAME_PLAYOFFS.value: {
        'columns': 'Rk,Player,Age,G,GS,MP,FG,FGA,FG%,3P,3PA,3P%,2P,2PA,2P%,eFG%,FT,FTA,FT%,ORB,DRB,TRB,AST,STL,BLK,TOV,PF,PTS',
        'headers': [],
        'drop': '',
        'extract_links': None
    },
    TeamTables.TOTALS_PLAYOFFS.value: {
        'columns': 'Rk,Player,Age,G,GS,MP,FG,FGA,FG%,3P,3PA,3P%,2P,2PA,2P%,eFG%,FT,FTA,FT%,ORB,DRB,TRB,AST,STL,BLK,TOV,PF,PTS',
        'headers': [],
        'drop': '',
        'extract_links': None
    },
    TeamTables.PER_36_MINUTE_PLAYOFFS.value: {
        'columns': 'Rk,Player,Age,G,GS,MP,FG,FGA,FG%,3P,3PA,3P%,2P,2PA,2P%,FT,FTA,FT%,ORB,DRB,TRB,AST,STL,BLK,TOV,PF,PTS',
        'headers': [],
        'drop': '',
        'extract_links': None
    },
    TeamTables.PER_100_POSS_PLAYOFFS.value: {
        'columns': 'Rk,Player,Age,G,GS,MP,FG,FGA,FG%,3P,3PA,3P%,2P,2PA,2P%,FT,FTA,FT%,ORB,DRB,TRB,AST,STL,BLK,TOV,PF,PTS,-,ORtg,DRtg',
        'headers': [],
        'drop': '-',
        'extract_links': None
    },
    TeamTables.ADVANCED_PLAYOFFS.value: {
        'columns': 'Rk,Player,Age,G,MP,PER,TS%,3PAr,FTr,ORB%,DRB%,TRB%,AST%,STL%,BLK%,TOV%,USG%,-,OWS,DWS,WS,WS/48,-,OBPM,DBPM,BPM,VORP',
        'headers': [],
        'drop': '-',
        'extract_links': None
    },
    TeamTables.SHOOTING_PLAYOFFS.value: {
        'columns': 'Rk,Player,Age,G,MP,FG%,Dist.,-,2P,0-3,3-10,10-16,16-3P,3P,-,2P,0-3,3-10,10-16,16-3P,3P,-,2P,3P,-,%FGA,#,-,%3PA,3P%,-,Att.,#',
        'headers': ['over_header'],
        'drop': '-',
        'extract_links': None
    },
    TeamTables.PLAY_BY_PLAY_PLAYOFFS.value: {
        'columns': 'Rk,Player,Age,G,MP,PG%,SG%,SF%,PF%,C%,OnCourt,On-Off,BadPass,LostBall,Shoot,Off.,Shoot,Off.,PGA,And1,Blkd',
        'headers': ['over_header'],
        'drop': '',
        'extract_links': None
    }

}

# -------------- LEAGUES TABLES --------------
CONFIG[LeaguesTables.INDEX] = {
    "COLUMNS": 'Season,Lg,Champion,MVP,Rookie of the Year,Points,Rebounds,Assists,Win Shares',
    "HEADERS": ['over_header thead']
}
CONFIG[LeaguesTables.SCHEDULE] = {
    "COLUMNS": 'Date,Start (ET),Visitor/Neutral,PTS,Home/Neutral,PTS,Box Score,OT,Attend.,Arena,Notes',
    "HEADERS": ['thead']
}
CONFIG[LeaguesTables.COACHES] = {
    "COLUMNS": 'Coach,Tm,#,#,G,W,L,G,W,L,G,W,L,W%,G,W,L,G,W,L,G,W,L',
    "HEADERS": ['thead']
}
CONFIG[StandingsTables.EASTERN_CONFERENCE] = {
    "COLUMNS": 'Eastern Conference,W,L,W/L%,GB,PS/G,PA/G,SRS',
    "HEADERS": ['over_header']
}
CONFIG[StandingsTables.WESTERN_CONFERENCE] = {
    "COLUMNS": 'Western Conference,W,L,W/L%,GB,PS/G,PA/G,SRS',
    "HEADERS": ['over_header']
}
CONFIG[StandingsTables.EXPANDED_STANDINGS] = {
    "COLUMNS": 'Rk,Team,Overall,Home,Road,E,W,A,C,SE,NW,P,SW,Pre,Post,≤3,≥10,Oct,Nov,Dec,Jan,Feb,Mar,Apr',
    "HEADERS": ['over_header']
}
CONFIG[StandingsTables.TEAM_VS_TEAM] = {
    "COLUMNS": 'Rk,Team,ATL,BOS,BRK,CHI,CHO,CLE,DAL,DEN,DET,GSW,HOU,IND,LAC,LAL,MEM,MIA,MIL,MIN,NOP,NYK,OKC,ORL,PHI,PHO,POR,SAC,SAS,TOR,UTA,WAS',
    "HEADERS": ['over_header']
}

CONFIG[PlayerStatsTables.TOTALS] = {
    "COLUMNS": 'Rk,Player,Pos,Age,Tm,G,GS,MP,FG,FGA,FG%,3P,3PA,3P%,2P,2PA,2P%,eFG%,FT,FTA,FT%,ORB,DRB,TRB,AST,STL,BLK,TOV,PF,PTS',
    "HEADERS": ['thead']
}
CONFIG[PlayerStatsTables.PER_GAME] = {
    "COLUMNS": 'Rk,Player,Pos,Age,Tm,G,GS,MP,FG,FGA,FG%,3P,3PA,3P%,2P,2PA,2P%,eFG%,FT,FTA,FT%,ORB,DRB,TRB,AST,STL,BLK,TOV,PF,PTS',
    "HEADERS": ['thead']
}
CONFIG[PlayerStatsTables.PER_36_MIN] = {
    "COLUMNS": 'Rk,Player,Pos,Age,Tm,G,GS,MP,FG,FGA,FG%,3P,3PA,3P%,2P,2PA,2P%,FT,FTA,FT%,ORB,DRB,TRB,AST,STL,BLK,TOV,PF,PTS',
    "HEADERS": ['thead']
}
CONFIG[PlayerStatsTables.PER_100_POSS] = {
    "COLUMNS": 'Rk,Player,Pos,Age,Tm,G,GS,MP,FG,FGA,FG%,3P,3PA,3P%,2P,2PA,2P%,FT,FTA,FT%,ORB,DRB,TRB,AST,STL,BLK,TOV,PF,PTS,ORtg,DRtg',
    "HEADERS": ['thead']
}
CONFIG[PlayerStatsTables.ADVANCED] = {
    "COLUMNS": 'Rk,Player,Pos,Age,Tm,G,MP,PER,TS%,3PAr,FTr,ORB%,DRB%,TRB%,AST%,STL%,BLK%,TOV%,USG%,OWS,DWS,WS,WS/48,OBPM,DBPM,BPM,VORP',
    "HEADERS": ['thead']
}
CONFIG[PlayerStatsTables.PLAY_BY_PLAY] = {
    "COLUMNS": 'Rk,Player,Pos,Age,Tm,G,MP,PG%,SG%,SF%,PF%,C%,OnCourt,On-Off,BadPass,LostBall,Shoot,Off.,Shoot,Off.,PGA,And1,Blkd',
    "HEADERS": ['over_header', 'thead']
}
CONFIG[PlayerStatsTables.SHOOTING] = {
    "COLUMNS": 'Rk,Player,Pos,Age,Tm,G,MP,FG%,Dist.,2P,0-3,3-10,10-16,16-3P,3P,2P,0-3,3-10,10-16,16-3P,3P,2P,3P,%FGA,#,%3PA,3P%,Att.,#',
    "HEADERS": ['over_header', 'thead']
}
CONFIG[PlayerStatsTables.ADJUSTED_SHOOTING] = {
    "COLUMNS": 'Rk,Player,Pos,Age,Team,G,MP,FG,2P,3P,eFG,FT,TS,FTr,3PAr,FG+,2P+,3P+,eFG+,FT+,TS+,FTr+,3PAr+,FG Add,TS Add',
    "HEADERS": ['over_header', 'thead', 'over_header thead', 'blank_table partial_table']
}

# -------------- BOXSCORES TABLES --------------
CONFIG[GameTables.LINE_SCORE] = {
    "COLUMNS": 'Team,Q1,Q2,Q3,Q4,Tota;',
    "HEADERS": ['over_header']
}
CONFIG[GameTables.FOUR_FACTORS] = {
    "COLUMNS": 'Team,Pace,eFG%,TOV%,ORB%,FT/FGA,ORtg',
    "HEADERS": ['over_header']
}
CONFIG[GameTables.BASIC] = {
    "COLUMNS": 'Player,MP,FG,FGA,FG%,3P,3PA,3P%,FT,FTA,FT%,ORB,DRB,TRB,AST,STL,BLK,TOV,PF,PTS,+/-',
    "HEADERS": ['over_header', 'thead']
}
CONFIG[GameTables.ADVANCED] = {
    "COLUMNS": 'Player,MP,TS%,eFG%,3PAr,FTr,ORB%,DRB%,TRB%,AST%,STL%,BLK%,TOV%,USG%,ORtg,DRtg,BPM',
    "HEADERS": ['over_header', 'thead']
}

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
