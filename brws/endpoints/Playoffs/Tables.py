from brws.library.base_enum import CustomEnum


class PlayoffsTables(CustomEnum):
    LEADERS = 'div_leaders'
    SCHEDULE = 'schedule'
    
class SummaryTables(CustomEnum):
    SERIES = 'all_playoffs'
    PER_GAME = 'per_game-team'
    PER_GAME_OPP = 'per_game-opponent'
    TOTAL = 'totals-team'
    TOTAL_OPP = 'totals-opponent'
    PER_POS = 'per_poss-team'
    PER_POS_OPP = 'per_poss-opponent'
    ADVANCED = 'advanced-team'
    SHOOTING = 'shooting-team'
    SHOOTING_OPP = 'shooting-opponent'
