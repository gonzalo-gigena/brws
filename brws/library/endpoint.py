import inspect
import os
import pandas as pd

from brws.library.http import HTTP
from brws.library.errors import InvalidLeague, InvalidTableName, InvalidTeamAbbreviation, InvalidType
from brws.endpoints.types_ import Leagues, Team
from brws.library.utils import get_leagues


class Endpoint(HTTP):
    def _check_date(self, day, month, year):
        # if the date is invalid, raises an exception
        date = pd.to_datetime(f"{year}-{month}-{day}")

    def _check_league(self, league, year):
        if league not in Leagues or league not in get_leagues(year):
            raise InvalidLeague(league)

    def _check_table(self, table, tables):
        if table not in tables:
            raise InvalidTableName(table)

    def _check_tables(self, tables, enum):
        if not tables:
            return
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
        #if table_name is not None and type(self._data) == dict:
        #    return 
        if not table_name:
            return self._data
        
        if str(table_name) not in self._data.keys():
            raise InvalidTableName(table_name)

        return self._data[str(table_name)]

    def _calling_directory(self):
        calling_script_path = inspect.stack()[2].filename
        calling_directory = os.path.dirname(os.path.abspath(calling_script_path))
        return calling_directory
