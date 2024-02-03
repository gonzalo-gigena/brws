from brws.library.response import Response
from brws.library.endpoint import Endpoint

class PlusMinusResponse(Response):
    def load_table(self, table_id, extract_links):
        data = {}
        try:
            table_element = self._find_elements('table', {'id': 'pbp'})
            data = table_element
        except Exception as e:
            print(e)
        return data


class PlusMinus(Endpoint):

    def __init__(self, game_reference, output=None, load=False, rewrite=False):
        self._endpoint = f'boxscores/pbp/{game_reference}.html'
        super().__init__(output, response=PlusMinusResponse)

        self.get_request(load, rewrite)
