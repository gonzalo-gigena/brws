import pandas as pd

from brws.endpoints.Team.Tables import LeadersTable
from brws.library.endpoint import Endpoint
from brws.library.response import Response
from brws.library.utils import get_reference


LEADERS_TABLE_ID_TO_URL = {
    LeadersTable.CAREER_LEADERS: 'leaders_career',
    LeadersTable.SEASON_LEADERS: 'leaders_season'
}

class LeadersResponse(Response):
    def process_data(self, **kwargs):
        table_id = kwargs['table']
        div_element = self._find_element('div', attrs={'id': table_id})
        table_elements = div_element.find_all('table', attrs={'class', 'columns'})

        data = pd.DataFrame(columns=['Type', 'Player Name', 'Player Reference'])
        rows = []
        for table_element in table_elements:
            caption_element = table_element.find('caption')
            caption = caption_element.get_text(strip=True)

            tr_element = table_element.find('tr', attrs={'class': 'first_place'})
            who = tr_element.find('td', class_='who')
            a_element = who.find('a')
            player = a_element.text.strip()
            reference = get_reference(a_element['href'], 'player')
            value = tr_element.find('td', class_='value').text.strip()

            new_row = {
                'Type': caption,
                'Player Name': player,
                'Player Reference': reference,
                'Value': value
            }
            rows.append(new_row)
        data = pd.concat([data, pd.DataFrame(rows)], ignore_index=True)
        return data

class Leaders(Endpoint):
    def __init__(self, team, table_id, **kwargs):
        self._check_team(team)
        self._check_table(table_id, LeadersTable)

        talbe_url = LEADERS_TABLE_ID_TO_URL[table_id]
        super().__init__(
            f'teams/{team}/{talbe_url}.html',
            kwargs.get('output', self._calling_directory()),
            response = LeadersResponse,
            table = table_id,
        )
        self.get_request(**kwargs)
