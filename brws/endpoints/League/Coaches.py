import pandas as pd

from brws.endpoints.types_ import LeaguesTables
from brws.library.constants import COACHES_COL
from brws.library.endpoint import Endpoint
from brws.library.response import Response
from brws.library.to_dataframe import convert_to_df
from brws.library.utils import get_reference

class CoachesResponse(Response):
    def process_data(self, **kwargs):
        table_id = kwargs['table']
        extract_links = kwargs['extract_links']
        table_element = self._find_element('table', {'id': table_id})

        df = convert_to_df(table_element, columns=COACHES_COL, extract_links=extract_links)
        df.dropna(axis=1, how='all', inplace=True)
        
        for column in df.columns:
            if column == 'Coach':
                df[['Coach', 'Coach Reference']] = df['Coach'].apply(lambda x: pd.Series(x))
                df['Coach Reference'] = df['Coach Reference'].apply(lambda x: get_reference(x))
            else:
                df[column] = df[column].apply(lambda x: x[0])
        return df

class Coaches(Endpoint):

    def __init__(self, league, season_end_year, **kwargs):
        self._check_league(league, season_end_year)

        self._endpoint = f'leagues/{league}_{season_end_year}_coaches.html'
        self._table = f'{league}_{LeaguesTables.COACHES}'
        self._response = CoachesResponse
        self._extract_links = 'body'
        self._output = kwargs.get('output', self._calling_directory())
        super().__init__()

        self.get_request(**kwargs)
