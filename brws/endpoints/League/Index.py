from brws.endpoints.League.columns import INDEX_COL
from brws.endpoints.League.tables import LeaguesTables
from brws.library.constants import REMOVE_DEFAULT
from brws.library.endpoint import Endpoint
from brws.library.response import Response
from brws.library.to_dataframe import convert_to_df

class IndexResponse(Response):
    def process_data(self, **kwargs):
        table_id = kwargs['table']

        table_element = self._find_element('table', {'id': table_id})
        df = convert_to_df(
            table_element,
            columns=INDEX_COL,
            remove_headers=REMOVE_DEFAULT
        )

        return df

class Index(Endpoint):

    def __init__(self, **kwargs):
        super().__init__(
            'leagues',
            kwargs.get('output', self._calling_directory()),
            response = IndexResponse,
            table = LeaguesTables.INDEX
        )

        self.get_request(**kwargs)
