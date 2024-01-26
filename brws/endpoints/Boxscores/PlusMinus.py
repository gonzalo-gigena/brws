from brws.library.response import Response
from brws.library.endpoint import Endpoint

class PlusMinusResponse(Response):
    def load_tables(self):
        data = {}
        try:
            table_element = self._find_elements('table', {'id': 'pbp'})
            data = table_element
        except Exception as e:
            print(e)
        return data


class PlusMinus(Endpoint):

    def __init__(self, game_reference, load=False, rewrite=False):
        endpoint = 'boxscores/pbp/{game_reference}.html'.format(
            game_reference=game_reference
        )
        super().__init__(endpoint, response=PlusMinusResponse)

        self.get_request(load, rewrite)

