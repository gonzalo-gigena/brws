from brws.endpoints.League.tables import PlayerStatsTables
from brws.library.constants import REMOVE_DEFAULT
from brws.library.endpoint import Endpoint
from brws.library.response import Response
from brws.library.to_dataframe import convert_to_df
from brws.library.utils import get_reference


PLAYER_STATS_TABLE_ID_TO_URL = {
    PlayerStatsTables.TOTALS.value: 'totals',
    PlayerStatsTables.PER_GAME.value: 'per_game',
    PlayerStatsTables.PER_36_MIN.value: 'per_minute',
    PlayerStatsTables.PER_100_POSS.value: 'per_poss',
    PlayerStatsTables.ADVANCED.value: 'advanced',
    PlayerStatsTables.PLAY_BY_PLAY.value: 'play-by-play',
    PlayerStatsTables.SHOOTING.value: 'shooting',
    PlayerStatsTables.ADJUSTED_SHOOTING.value: 'adj_shooting'
}

class PlayerStatsReponse(Response):
    def process_data(self, **kwargs):
        table_id = kwargs['table']
        table_element = self._find_element('table', {'id': table_id})

        df = convert_to_df(
            table_element,
            extract_links='body',
            remove_headers=REMOVE_DEFAULT
        )
        unnamed_columns = df.columns[df.columns.str.startswith('Unnamed')]
        df.drop(columns=unnamed_columns, inplace=True)

        for column in df.columns:
            if column == 'Player':
                df['Player Reference'] = df['Player'].apply(lambda x: get_reference(x[1], 'player'))
            if column == 'Tm':
                df['Tm'] = df['Tm'].apply(lambda x: get_reference(x[1]) if x[1] != None else x[0])
            else:
                df[column] = df[column].apply(lambda x: x[0])

        df.index = df.index.map(lambda x: x[0])

        return df

class PlayerStats(Endpoint):

    def __init__(self, league, season_end_year, table_id, **kwargs):
        self._check_league(league, season_end_year)
        self._check_table(table_id, PlayerStatsTables)

        table_url = PLAYER_STATS_TABLE_ID_TO_URL[table_id.value]
        super().__init__(
            f'leagues/{league}_{season_end_year}_{table_url}.html',
            kwargs.get('output', self._calling_directory()),
            table = table_id,
            response = PlayerStatsReponse
        )

        self.get_request(**kwargs)
