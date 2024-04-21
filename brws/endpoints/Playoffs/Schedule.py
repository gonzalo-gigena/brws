import pandas as pd

from brws.library.Row import ScheduleRow
from brws.endpoints.Playoffs.Tables import PlayoffsTables
from brws.library.response import Responsev2
from brws.library.endpoint import Endpoint

class ScheduleResponse(Responsev2):
    def process_data(self, **kwargs):
        rows = []
        table_id = kwargs['table']

        table_element = self._find_elements(self._table_query(table_id))[0]
        trs = table_element.xpath(self._exclude_rows_query())
        for tr in trs:
            rows.append(ScheduleRow(tr).to_dict())

        return pd.DataFrame(data=rows)

class Schedule(Endpoint):
    def __init__(self, league, season_end_year, **kwargs):
        self._check_league(league, season_end_year)

        super().__init__(
            f'playoffs/{league}_{season_end_year}_games.html',
            kwargs.get('output', self._calling_directory()),
            response = ScheduleResponse,
            table = PlayoffsTables.SCHEDULE
        )

        self.get_request(**kwargs)
