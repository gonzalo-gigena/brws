from brws.endpoints.League.columns import ROOKIES_COL
from brws.endpoints.League.tables import RookiesTables
from brws.library.endpoint import Endpoint
from brws.library.constants import REMOVE_DEFAULT
from brws.library.response import Response
from brws.library.to_dataframe import convert_to_df
from brws.library.utils import get_reference


ROOKIES_TABLE_ID_TO_URL = {
    RookiesTables.CAREER.value: 'rookies-career-stats',
    RookiesTables.ROOKIE_SEASON.value: 'rookies-season-stats'
}


class RookiesResponse(Response):
    def process_data(self, **kwargs):
        table_id = kwargs['table']
        table_element = self._find_element('table', attrs={'id': table_id})

        table = convert_to_df(
            table_element,
            extract_links='body',
            remove_headers=REMOVE_DEFAULT
        )
        for column in table.columns:
            if column == 'Player':
                table['Player Reference'] = table['Player'].apply(
                    lambda x: get_reference(x[1], reference_type='player')
                )
            if column == 'Debut':
                table['Debut'] = table['Debut'].apply(
                    lambda x: get_reference(x[1])
                )
            else:
                table[column] = table[column].apply(lambda x: x[0])

        table.columns = ROOKIES_COL
        return table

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
