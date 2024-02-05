from brws.library.http import HTTP
from brws.library.errors import InvalidLeague, InvalidTableName, InvalidTeamAbbreviation, InvalidType
from brws.endpoints.types_ import Leagues, Team
from brws.library.utils import get_leagues


class Endpoint(HTTP):
    def __init__(self, output, response=None, table=None, tables=None, extract_links=None):
        super().__init__(response, output)
        self._table = table
        self._tables = tables
        self._extract_links = extract_links

    def _check_league(self, league, year):
        if league not in Leagues or league not in get_leagues(year):
            raise InvalidLeague(league)

    def _check_table(self, table, tables):
        if table not in tables:
            raise InvalidTableName(table)

    def _check_tables(self, tables, enum):
        for table in tables:
            if table not in enum:
                raise InvalidTableName(table)

    def _check_team(self, team):
        if team not in Team:
            raise InvalidTeamAbbreviation(team)

    def _check_type(self, type_, table, tables):
        if type_ not in tables:
            raise InvalidType(type_, table)

    def get_tables(self):
        return self._data.keys()

    def get_table(self, table_name=None):
        if not table_name:
            return self._data
        if table_name not in self._data.keys():
            raise InvalidTableName(table_name)

        return self._data[table_name]

    def load(self):
        self._load_response()

    def get_request(self, load, rewrite):
        self._send_request(rewrite)
        if load:
            self._load_response()

    def _load_response(self):
        if self._table is not None:
            self._data = self._response.load_table(self._table, self._extract_links)
        else:
            self._data = self._response.load_tables(self._tables)
