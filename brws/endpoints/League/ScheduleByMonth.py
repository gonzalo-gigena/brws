import pandas as pd

from brws.endpoints.types_ import LeaguesTables
from brws.library.response import Response
from brws.library.endpoint import Endpoint
from brws.library.to_dataframe import convert_to_df
from brws.library.utils import get_date, get_reference, get_team

class ScheduleByMonthResponse(Response):
    def get_months(self):
        month_elements = self._find_element('div', attrs={'class': 'filter'}).find_all('a')
        months = ['-'.join(element.get_text(strip=True).lower().split(' ')) for element in month_elements]
        return months

    def load_table(self, table_id, extract_links=None):
        columns = ['Date', 'Start (ET)', 'Visitor', 'Visitor PTS', 'Home', 'Home PTS',
       'Game Reference', 'OT', 'Attendance', 'Arena', 'Notes']

        table_element = self._find_element('table', {'id': table_id})

        df = convert_to_df(table_element, extract_links)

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
                'Start (ET)': df['Start (ET)'][index][1] if start_time else None,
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
        self._endpoint = f'leagues/{league}_{season_end_year}_games{month_suffix}.html'
        self._table = LeaguesTables.SCHEDULE
        self._extract_links = 'body'
        self._response = ScheduleByMonthResponse
        self._output = kwargs.get('output', self._calling_directory())
        super().__init__()

        load = kwargs.get('load', False)
        save = kwargs.get('save', False)
        rewrite = kwargs.get('rewrite', False)

        self.get_request(load, save, rewrite)
        self.__months = self._response.get_months()

    def get_months(self):
        return self.__months
