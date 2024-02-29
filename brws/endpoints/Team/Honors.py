import pandas as pd

from brws.endpoints.types_ import HonorsTable, TeamTable
from brws.library.endpoint import Endpoint
from brws.library.response import Response
from brws.library.utils import get_reference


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
    def __init__(self, team, table, **kwargs):
        self._check_team(team)
        self._check_table(table, HonorsTable)

        super().__init__(
            f'teams/{team}/{table}.html',
            kwargs.get('output', self._calling_directory()),
            response = HonorsResponse,
            table = TeamTable.HONORS,
        )
        self.get_request(**kwargs)
