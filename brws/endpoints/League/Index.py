from brws.endpoints.types_ import LeaguesTables
from brws.library.constants import INDEX_COL
from brws.library.endpoint import Endpoint
from brws.library.response import Response
from brws.library.to_dataframe import convert_to_df

class IndexResponse(Response):
    def process_data(self, **kwargs):
        table_id = kwargs['table']

        table_element = self._find_element('table', {'id': table_id})
        df = convert_to_df(table_element, columns=INDEX_COL)

        return df

class Index(Endpoint):

    def __init__(self, **kwargs):
        self._endpoint = 'leagues'
        self._response = IndexResponse
        self._table = LeaguesTables.INDEX
        self._output = kwargs.get('output', self._calling_directory())
        super().__init__()

        self.get_request(**kwargs)
