from brws.endpoints.League.columns import COACHES_COL
from brws.endpoints.League.tables import LeaguesTables
from brws.library.constants import REMOVE_DEFAULT
from brws.library.endpoint import Endpoint
from brws.library.response import Response
from brws.library.to_dataframe import convert_to_df
from brws.library.utils import get_reference

class CoachesResponse(Response):
    def process_data(self, **kwargs):
        table_id = kwargs['table']
        extract_links = kwargs['extract_links']
        table_element = self._find_element('table', {'id': table_id})

        df = convert_to_df(
            table_element,
            extract_links=extract_links,
            remove_headers=REMOVE_DEFAULT
        )
        unnamed_columns = df.columns[df.columns.str.startswith('Unnamed')]
        df.drop(columns=unnamed_columns, inplace=True)

        for column in df.columns:
            if column == 'Coach':
                df['Coach Reference'] = df['Coach'].apply(lambda x: get_reference(x[1]))

            df[column] = df[column].apply(lambda x: x[0])

        df.columns = COACHES_COL

        return df

class Coaches(Endpoint):

    def __init__(self, league, season_end_year, **kwargs):
        self._check_league(league, season_end_year)

        super().__init__(
            f'leagues/{league}_{season_end_year}_coaches.html',
            kwargs.get('output', self._calling_directory()),
            response = CoachesResponse,
            extract_links = 'body',
            table = f'{league}_{LeaguesTables.COACHES}'
        )

        self.get_request(**kwargs)
