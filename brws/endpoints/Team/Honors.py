import pandas as pd

from brws.endpoints.Team.Tables import HonorsTable
from brws.library.endpoint import Endpoint
from brws.library.response import Response
from brws.library.utils import get_reference

HONORS_TABLE_ID_TO_URL = {
    HonorsTable.ALL_STAR: 'all_star',
    HonorsTable.HALL_OF_FAME: 'hof'
}

class HonorsResponse(Response):
    def process_data(self, **kwargs):
        table_id = kwargs['table']
        div_element = self._find_element('div', attrs={'id': table_id})
        table_elements = div_element.find_all('table', attrs={'class', 'no_columns'})

        data = pd.DataFrame(columns=['Season', 'Player Name', 'Player Reference'])
        rows = []
        for table_element in table_elements:
            caption_element = table_element.find('caption')
            season = caption_element.get_text(strip=True)

            a_elements = table_element.find_all('a')

            for a_element in a_elements:
                player = a_element.text.strip()
                reference = get_reference(a_element['href'], 'player')

                new_row = {
                    'Season': season,
                    'Player Name': player,
                    'Player Reference': reference,
                }
                rows.append(new_row)
        data = pd.concat([data, pd.DataFrame(rows)], ignore_index=True)
        return data

class Honors(Endpoint):
    def __init__(self, team, table_id, **kwargs):
        self._check_team(team)
        self._check_table(table_id, HonorsTable)

        table_url = table_id
        super().__init__(
            f'teams/{team}/{table_url}.html',
            kwargs.get('output', self._calling_directory()),
            response = HonorsResponse,
            table = table_id,
        )
        self.get_request(**kwargs)
