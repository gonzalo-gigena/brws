import inspect
import os
from typing import Any, Dict, Iterable, Optional, Union

import pandas as pd

from brws.endpoints.types_ import Leagues, Table, Tables, Team
from brws.library.errors import (
  InvalidLeague,
  InvalidTableName,
  InvalidTeamAbbreviation,
  InvalidType,
)
from brws.library.http import HTTP
from brws.library.utils import get_leagues


class Endpoint(HTTP):
  def _check_date(self, day: int, month: int, year: int) -> None:
    # raises if the date is invalid
    pd.to_datetime(f'{year}-{month}-{day}')

  def _check_league(self, league: Leagues, year: int) -> None:
    if league not in Leagues or league not in get_leagues(year):
      raise InvalidLeague(league)

  def _check_table(self, table: Table, tables: Iterable[Table]) -> None:
    if table not in tables:
      raise InvalidTableName(table)

  def _check_tables(self, tables: Optional[Iterable[Table]], enum: Tables) -> None:
    if not tables:
      return
    for table in tables:
      if table not in enum:
        raise InvalidTableName(table)

  def _check_team(self, team: Team) -> None:
    if team not in Team:
      raise InvalidTeamAbbreviation(team)

  def _check_type(self, type_: str, table: Table, tables: Iterable[Table]) -> None:
    if type_ not in tables:
      raise InvalidType(type_, table)

  def get_tables(self) -> Iterable[Table]:
    if self._data is None:
      return []
    return self._data.keys()

  def get_table(
      self, table_name: Optional[Table] = None
  ) -> Union[pd.DataFrame, Dict[Table, pd.DataFrame], Any]:
    if not table_name:
      return self._data
    if table_name not in self._data.keys():
      raise InvalidTableName(table_name)

    return self._data[table_name]

  def _calling_directory(self) -> str:
    calling_script_path = inspect.stack()[2].filename
    calling_directory = os.path.dirname(os.path.abspath(calling_script_path))
    return calling_directory
