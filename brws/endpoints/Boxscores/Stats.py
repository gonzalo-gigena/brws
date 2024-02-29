import re

from brws.endpoints.Boxscores.tables import StatsTables, Period
from brws.library.constants import REMOVE_DEFAULT
from brws.library.response import Response
from brws.library.endpoint import Endpoint
from brws.library.to_dataframe import convert_to_df


class StatsResponse(Response):
    """
    Depending on the season the game was played the amount of tables varies
    for instance in the first nba season the four factors table does not exist
    """

    def get_filters(self):
        try:
            filter_elements = self._find_element('div', attrs={'class': 'filter'}).find_all('a')
            filters = ['-'.join(element.get_text(strip=True).lower().split(' ')) for element in filter_elements]
            return filters
        except AttributeError:
            return None

    def get_scores(self):
        try:
            scorebox_div = self._find_element('div', attrs={'class': 'scorebox'})
            score_divs = scorebox_div.find_all('div', attrs={'class':'scores'})
            scores = [div.find_next_sibling('div').get_text(strip=True) for div in score_divs]
            return scores
        except AttributeError:
            return None

    def process_data(self, **kwargs):
        data = {}
        simple_tables = [StatsTables.LINE_SCORE, StatsTables.FOUR_FACTORS]
        for table_id in simple_tables:
            table = self._find_element('table', {'id': table_id})
            if table:
                data[table_id.value] = convert_to_df(table, remove_headers=REMOVE_DEFAULT)

        for period_type in Period:

            game_tables = [StatsTables.BASIC]
            if period_type == Period.GAME:
                game_tables.append(StatsTables.ADVANCED)

            for game_table in game_tables:
                # This is for q1, q2, h1, q3, q4 , h2, game_basic and game_advanced
                name_and_tables = self.__find_boxscores(game_table, period_type)
                for table_name, table in name_and_tables:
                    data[table_name] = table

        scores = self.get_scores()
        filters = self.get_filters()
        
        if scores:
            data['scores'] = self.get_scores()
        if filters:
            data['filters'] = self.get_filters()
        
        return data

    def __find_boxscores(self, table_id, period_type):
        pattern = f'^box-[a-zA-Z]+-{period_type}-{table_id}'

        table_elements = self._find_elements('table', {'id': re.compile(pattern)})
        name_and_tables = [
            (
                element.get('id'),
                convert_to_df(element, extract_links='body', remove_headers=REMOVE_DEFAULT)
            ) for element in table_elements
        ]

        return name_and_tables


class Stats(Endpoint):

    def __init__(self, game_reference, **kwargs):
        super().__init__(
            f'boxscores/{game_reference}.html',
            kwargs.get('output', self._calling_directory()),
            response = StatsResponse
        )

        self.get_request(**kwargs)
