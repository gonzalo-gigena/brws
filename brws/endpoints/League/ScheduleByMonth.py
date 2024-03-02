import pandas as pd

from brws.endpoints.League.Tables import LeaguesTables
from brws.endpoints.League.Columns import SCHEDULE_BY_MONTH_COL
from brws.library.constants import REMOVE_DEFAULT
from brws.library.response import Response
from brws.library.endpoint import Endpoint
from brws.library.to_dataframe import convert_to_df
from brws.library.utils import get_date, get_reference, get_team

class ScheduleByMonthResponse(Response):
    def get_months(self):
        month_elements = self._find_element('div', attrs={'class': 'filter'}).find_all('a')
        months = ['-'.join(element.get_text(strip=True).lower().split(' ')) for element in month_elements]
        return months

    def process_data(self, **kwargs):
        table_id = kwargs['table']
        extract_links = kwargs['extract_links']
        columns = list(SCHEDULE_BY_MONTH_COL)
        
        table_element = self._find_element('table', {'id': table_id})
        df = convert_to_df(table_element, extract_links=extract_links, remove_headers=REMOVE_DEFAULT)

        start_time = True
        if 'Start (ET)' not in df.columns:
            columns.pop(1) # Remove 'Start (ET)' columns
            start_time = False
        df.columns = columns

        columns.pop(-1) # Remove 'Notes' columns
        data = pd.DataFrame(columns=columns)

        new_rows = []
        for index in df.index:
            new_row = {
                'Date': get_date(df['Date'][index][1]),
                'Start (ET)': df['Start (ET)'][index][0] if start_time else None,
                'Visitor': get_team(df['Visitor'][index][1]),
                'Visitor PTS': df['Visitor PTS'][index][0],
                'Home': get_team(df['Home'][index][1]),
                'Home PTS': df['Home PTS'][index][0],
                'Game Reference': get_reference(df['Game Reference'][index][1]),
                'OT': df['OT'][index][0],
                'Attendance': df['Attendance'][index][0],
                'Arena': df['Arena'][index][0],
            }
            new_rows.append(new_row)

        data = pd.concat([data, pd.DataFrame(new_rows)], ignore_index=True)
        return data

class ScheduleByMonth(Endpoint):
    __months = []

    def __init__(self, league, season_end_year, month=None, **kwargs):
        self._check_league(league, season_end_year)

        month_suffix = f'-{month}' if month else ''
        super().__init__(
            f'leagues/{league}_{season_end_year}_games{month_suffix}.html',
            kwargs.get('output', self._calling_directory()),
            response = ScheduleByMonthResponse,
            extract_links = 'body',
            table = LeaguesTables.SCHEDULE
        )

        self.get_request(**kwargs)
        self.__months = self._response.get_months()

    def get_months(self):
        return self.__months
