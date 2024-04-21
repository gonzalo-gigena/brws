import pandas as pd

from brws.endpoints.League.Rows import RookiesRow
from brws.endpoints.League.Tables import RookiesTables
from brws.library.endpoint import Endpoint
from brws.library.response import Responsev2


ROOKIES_TABLE_ID_TO_URL = {
    RookiesTables.CAREER.value: 'rookies-career-stats',
    RookiesTables.ROOKIE_SEASON.value: 'rookies-season-stats'
}


class RookiesResponse(Responsev2):
    def process_data(self, **kwargs):
        rows = []
        table_id = kwargs['table']

        table_element = self._find_elements(self._table_query(table_id))[0]
        trs = table_element.xpath(self._exclude_rows_query())
        for tr in trs:
            rows.append(RookiesRow(tr).to_dict())
            break

        return pd.DataFrame(data=rows)

class Rookies(Endpoint):

    def __init__(self, league, season_end_year, table_id, **kwargs):
        self._check_league(league, season_end_year)
        self._check_table(table_id, RookiesTables)

        table_url = ROOKIES_TABLE_ID_TO_URL[table_id.value]
        super().__init__(
            f'leagues/{league}_{season_end_year}_{table_url}.html',
            kwargs.get('output', self._calling_directory()),
            table = table_id,
            response = RookiesResponse
        )

        self.get_request(**kwargs)