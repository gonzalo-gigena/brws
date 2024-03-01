from brws.endpoints.Team.Tables import PeopleTables
from brws.library.endpoint import Endpoint
from brws.library.response import Response
from brws.library.utils import get_reference


PEOPLE_TABLE_ID_TO_URL = {
    PeopleTables.PLAYERS.value: 'players',
    PeopleTables.COACHES.value: 'coaches',
    PeopleTables.EXECUTIVES.value: 'executives',
}

class PeopleResponse(Response):
    def process_data(self, **kwargs):
        table_id = kwargs['table']
        extract_links = kwargs['extract_links']

        df = self._load_table(table_id, extract_links)
        column = 'Player'

        if table_id == PeopleTables.COACHES:
            column = 'Coach'
        elif table_id == PeopleTables.EXECUTIVES:
            column = 'Executive'

        df.index = df.index.map(lambda x: x[0])

        for c in df.columns:
            if c == column:
                df[f'{column} Reference'] = df[column].apply(
                    lambda x: get_reference(x[1], 'player' if c == 'Player' else 'game/team')
                )
            df[c] = df[c].apply(lambda x: x[0])
        return df


class People(Endpoint):

    def __init__(self, team, table_id, **kwargs):
        self._check_team(team)
        self._check_table(table_id, PeopleTables)

        table_url = PEOPLE_TABLE_ID_TO_URL[table_id.value]
        super().__init__(
            f'teams/{team}/{table_url}.html',
            kwargs.get('output', self._calling_directory()),
            response = PeopleResponse,
            table = table_id,
            extract_links='body'
        )

        self.get_request(**kwargs)
