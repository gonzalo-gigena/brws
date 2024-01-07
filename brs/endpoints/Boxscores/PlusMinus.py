from brs.library.http import HTTP, Response


class PlusMinusResponse(Response):
    def load_tables(self):
        data = {}
        try:
            table_element = self._find_elements('table', {'id': 'pbp'})
            data = table_element
        except Exception as e:
            print(e)
        return data


class PlusMinus(HTTP):

    def __init__(self, game_reference):
        self._response = PlusMinusResponse
        self._endpoint = 'boxscores/pbp/{game_reference}.html'.format(
            game_reference=game_reference
        )

        self.get_request()

    def get_request(self):
        self.send_request()
        # self.__load_response()

    def __load_response(self):
        self._data = self._response.load_tables()

    def get_table(self):
        return self._data
