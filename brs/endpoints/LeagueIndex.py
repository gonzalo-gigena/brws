from brs.endpoints._types import LeaguesTables
from brs.library.http import HTTP


class LeagueIndex(HTTP):

    def __init__(self):
        self._endpoint = 'leagues'
        self.get_request()

    def get_request(self):
        self.send_request()
        self.__load_response()

    def __load_response(self):
        self._data = self._response.load_table(LeaguesTables.INDEX)

    def get_table(self):
        return self._data


index = LeagueIndex()
print(index.get_table())
