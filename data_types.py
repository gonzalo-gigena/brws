from enum import Enum, EnumMeta

class CustomEnum(Enum):
    def __contains__(cls, item):
        try:
            cls(item)
        except ValueError:
            return False
        return True   
    
    def __str__(self):
        return self.value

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

class Conference(Enum):
    EASTERN = "EASTERN"
    WESTERN = "WESTERN"


class Division(Enum):
    ATLANTIC = "ATLANTIC"
    CENTRAL = "CENTRAL"
    MIDWEST = "MIDWEST"
    NORTHWEST = "NORTHWEST"
    PACIFIC = "PACIFIC"
    SOUTHEAST = "SOUTHEAST"
    SOUTHWEST = "SOUTHWEST"


DIVISIONS_TO_CONFERENCES = {
    Division.ATLANTIC: Conference.EASTERN,
    Division.CENTRAL: Conference.EASTERN,
    Division.SOUTHEAST: Conference.EASTERN,
    Division.MIDWEST: Conference.WESTERN,
    Division.PACIFIC: Conference.WESTERN,
    Division.SOUTHWEST: Conference.WESTERN,
    Division.NORTHWEST : Conference.WESTERN
}


class Months(CustomEnum):
    OCTOBER = 'october'
    NOVEMBER = 'november'
    DECEMBER = 'december'
    JANUARY = 'january'
    FEBRUARY = 'february'
    MARCH = 'march'
    APRIL = 'april'
    MAY = 'may'
    JUNE = 'june'

#Table name to id
class PlayerStatsTables(CustomEnum):
    TOTALS = 'totals_stats'
    PER_GAME = 'per_game_stats'
    PER_36_MIN = 'per_minute_stats'
    PER_100_POSS = 'per_poss_stats'
    ADVANCED = 'advanced_stats'
    PLAY_BY_PLAY = 'pbp_stats'
    SHOOTING = 'shooting_stats'
    ADJUSTED_SHOOTING = 'adj-shooting'

class LeaguesTables(CustomEnum):
    SCHEDULE = 'schedule'
    INDEX = 'stats'
    COACHES = 'NBA_coaches'