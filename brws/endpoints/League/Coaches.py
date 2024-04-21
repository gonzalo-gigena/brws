import pandas as pd

from brws.endpoints.League.Rows import CoachesRow
from brws.endpoints.League.Tables import LeaguesTables
from brws.library.endpoint import Endpoint
from brws.library.response import Responsev2

class CoachesResponse(Responsev2):
    def process_data(self, **kwargs):
        rows = []
        table_id = kwargs['table']
        table_element = self._find_elements(self._table_query(table_id))[0]

        trs = table_element.xpath(self._rows_query())
        for tr in trs:
            rows.append(CoachesRow(tr).to_dict())

        return pd.DataFrame(data=rows)

class Coaches(Endpoint):

    def __init__(self, league, season_end_year, **kwargs):
        self._check_league(league, season_end_year)

        super().__init__(
            f'leagues/{league}_{season_end_year}_coaches.html',
            kwargs.get('output', self._calling_directory()),
            response = CoachesResponse,
            table = f'{league}_{LeaguesTables.COACHES}'
        )

        self.get_request(**kwargs)
