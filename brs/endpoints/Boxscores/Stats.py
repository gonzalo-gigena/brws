import re

from brs.endpoints.types_ import GameTables, PeriodType
from brs.library.errors import InvalidTableName
from brs.library.http import HTTP, Response
from brs.library.to_dataframe import convert_to_df


class StatsResponse(Response):
    """
    Depending on the season the game was played the amount of tables varies
    for instance in the first nba season the four factors table does not exist
    """

    def get_filters(self):
        filter_elements = self._find_element('div', attrs={'class': 'filter'}).find_all('a')
        filters = ['-'.join(element.get_text(strip=True).lower().split(' ')) for element in filter_elements]
        return filters
    
    def get_scores(self):
        scorebox_div = self._find_element('div', attrs={'class': 'scorebox'})
        score_divs = scorebox_div.find_all('div', attrs={'class':'scores'})
        scores = [div.find_next_sibling('div').get_text(strip=True) for div in score_divs]
        return scores

    def load_tables(self):
        data = {}
        # simple_tables = [GameTables.LINE_SCORE, GameTables.FOUR_FACTORS]
        # for table in simple_tables:
        #    try:
        #        data[table.value] = self._find_element('table', {'id': table})
        #    except Exception as e:
        #        print(e)

        for period_type in PeriodType:

            game_tables = [GameTables.BASIC]
            if period_type == PeriodType.GAME:
                game_tables.append(GameTables.ADVANCED)

            for game_table in game_tables:
                # This is for q1, q2, h1, q3, q4 , h2, game_basic and game-advanced
                try:
                    name_and_tables = self.__find_boxscores(game_table, period_type)
                    for table_name, table in name_and_tables:
                        data[table_name] = table
                except Exception as e:
                    print(e)
        return data

    def __find_boxscores(self, table_id, period_type):

        pattern = '^box-[a-zA-Z]+-{period_type}-{table_id}'.format(
            period_type=period_type,
            table_id=table_id
        )

        table_elements = self._find_elements('table', {'id': re.compile(pattern)})
        name_and_tables = [(element.get('id'), convert_to_df(element, extract_links='body')) for element in table_elements]

        return name_and_tables


class GameStats(HTTP):
    __filters = []
    __scores = []

    def __init__(self, game_reference):
        self._response = StatsResponse
        self._endpoint = 'boxscores/{game_reference}.html'.format(
            game_reference=game_reference
        )

        self.get_request()

    def get_request(self):
        self.send_request()
        self.__load_response()

    def __load_response(self):
        self._data = self._response.load_tables()
        #self.__filters = self._response.get_filters()
        #self.__scores = self._response.get_scores()

    def get_tables(self):
        return self._data.keys()

    def get_filters(self):
        return self.__filters

    def get_scores(self):
        return self.__scores

    def get_table(self, table_name):
        if table_name not in self._data.keys():
            raise InvalidTableName(table_name)

        return self._data[table_name]
