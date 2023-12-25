from brs.endpoints.types_ import PlayerStatsTables, TeamPeopleTables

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
