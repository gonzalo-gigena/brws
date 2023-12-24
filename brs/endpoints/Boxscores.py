import re

from brs.endpoints._types import GameTables, Location, PeriodType
from brs.library.errors import InvalidTableName, InvalidPeriodType, InvalidLocation
from brs.library.http import HTTP, Response


class BoxscoreGameResponse(Response):
    """
    Depending on the season the game was played the amount of tables varies
    for instance in the first nba season the four factors table does not exist
    """

    def load_response(self):
        data = {}
        simple_tables = [GameTables.LINE_SCORE, GameTables.FOUR_FACTORS]
        for table in simple_tables:
            try:
                data[table.value] = self._find_table(table)
            except:
                pass

        table_name = 'box-{}-{}-{}'
        for location in Location:
            for period_type in PeriodType:

                game_tables = [GameTables.BASIC]
                if period_type == PeriodType.GAME:
                    game_tables.append(GameTables.ADVANCED)

                for game_table in game_tables:
                    try:
                        # This is for q1, q2, h1, q3, q4 , h2, game_basic and game_advanced
                        if period_type == PeriodType.OT:
                            start = 1
                            while True:
                                # WHen there are no ot it throws an exception
                                ot = PeriodType.OT.value.format(num=start)
                                ot_boxscore = self.__find_boxscores(game_table, location, ot)
                                data_key = table_name.format(location, ot, game_table)
                                data[data_key] = ot_boxscore
                                start = start + 1
                        boxscore = self.__find_boxscores(game_table, location, period_type)
                        data_key = table_name.format(location, period_type, game_table)
                        data[data_key] = boxscore
                    except :
                        pass
        return data

    def __find_boxscores(self, table_id, location, period_type):

        pattern = '^box-[a-zA-Z]+-{period_type}-{table_id}'.format(
            period_type=period_type,
            table_id=table_id
        )

        index = 0
        if location == Location.HOME:
            index = -1

        table = self._find_tables(re.compile(pattern))[index]
        df = self._convert_to_df(table)

        return df


class BoxscoreGame(HTTP):
    __pattern = 'box-{location}-{period_type}-{table_id}'

    def __init__(self, game_reference, headers=None, timeout=10):
        self._response = BoxscoreGameResponse
        self._endpoint = 'boxscores/{game_reference}.html'.format(
            game_reference=game_reference
        )

        if headers is not None:
            self._headers = headers
        self._timeout = timeout

        self.get_request()

    def get_request(self):
        self.send_request()
        self.__load_response()

    def __load_response(self):
        self._data = self._response.load_response()

    def get_tables(self):
        return self._data.keys()

    def get_table(self, table_id, location, period_type):
        if table_id not in GameTables and table_id not in self._data.keys():
            raise InvalidTableName(table_id)
        if period_type not in PeriodType:
            raise InvalidPeriodType(period_type)
        if location not in Location:
            raise InvalidLocation(location)

        data_key = self.__pattern.format(
            location=location,
            period_type=period_type,
            table_id=table_id
        )
        return self._data[data_key]


nuggets = BoxscoreGame('202310240DEN')
spurs = BoxscoreGame('202310270SAS')
print(nuggets.get_tables())


