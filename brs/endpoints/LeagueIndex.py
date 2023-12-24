from brs.endpoints._types import LeaguesTables
from brs.library.http import HTTP


class LeagueIndex(HTTP):

    def __init__(self, headers=None, timeout=10):
        self._endpoint = 'leagues'

        if headers is not None:
            self._headers = headers
        self._timeout = timeout

        self.get_request()

    def get_request(self):
        self.send_request()
        self.__load_response()

    def __load_response(self):
        self._data = self._response.load_response(LeaguesTables.INDEX)

    def get_table(self):
        return self._data


index = LeagueIndex()
print(index.get_table())
