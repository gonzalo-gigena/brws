import pandas as pd

from brws.endpoints.League.Rows import ScheduleByMonthRow
from brws.endpoints.League.Tables import LeaguesTables
from brws.library.response import Responsev2
from brws.library.endpoint import Endpoint

class ScheduleByMonthResponse(Responsev2):
    def get_months(self):
        months = self._find_elements("//div[@class='filter']//a/text()")
        return [month.lower() for month in months]

    def process_data(self, **kwargs):
        rows = []
        table_id = kwargs['table']

        table_element = self._find_elements(self._table_query(table_id))[0]
        trs = table_element.xpath(self._exclude_rows_query())
        for tr in trs:
            rows.append(ScheduleByMonthRow(tr).to_dict())

        return pd.DataFrame(data=rows)

class ScheduleByMonth(Endpoint):
    __months = []

    def __init__(self, league, season_end_year, month=None, **kwargs):
        self._check_league(league, season_end_year)

        month_suffix = f'-{month}' if month else ''
        super().__init__(
            f'leagues/{league}_{season_end_year}_games{month_suffix}.html',
            kwargs.get('output', self._calling_directory()),
            response = ScheduleByMonthResponse,
            table = LeaguesTables.SCHEDULE
        )

        self.get_request(**kwargs)
        self.__months = self._response.get_months()

    def get_months(self):
        return self.__months
