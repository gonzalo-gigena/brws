from brws.library.response import Response
from brws.library.endpoint import Endpoint

class PlusMinusResponse(Response):
    #TODO
    def process_data(self, **kwargs):
        data = {}
        try:
            table_element = self._find_elements('table', {'id': 'pbp'})
            data = table_element
        except AttributeError as e:
            print(e)
        return data


class PlusMinus(Endpoint):

    def __init__(self, game_reference, **kwargs):
        super().__init__(
            f'boxscores/pbp/{game_reference}.html',
            kwargs.get('output', self._calling_directory()),
            response = PlusMinusResponse
        )

        self.get_request(**kwargs)
