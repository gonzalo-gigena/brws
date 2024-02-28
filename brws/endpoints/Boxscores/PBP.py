from brws.library.endpoint import Endpoint
from brws.library.response import Response


class PBPResponse(Response):
    #TODO
    def process_data(self, **kwargs):
        table_id = kwargs['table']
        try:
            table_element = self._find_elements('table', {'id': table_id})
            data = table_element
        except AttributeError as e:
            print(e)
        return data


class PBP(Endpoint):

    def __init__(self, game_reference, **kwargs):
        super().__init__(
            f'boxscores/pbp/{game_reference}.html',
            kwargs.get('output', self._calling_directory()),
            response = PBPResponse
        )

        self.get_request(**kwargs)
