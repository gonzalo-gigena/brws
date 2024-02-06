import pandas as pd

from brws.endpoints.types_ import LeaguesTables
from brws.library.response import Response
from brws.library.endpoint import Endpoint
from brws.library.utils import get_reference

class LeadersResponse(Response):
    def get_months(self):
        month_elements = self._find_element('div', attrs={'class': 'filter'}).find_all('a')
        months = ['-'.join(element.get_text(strip=True).lower().split(' ')) for element in month_elements]
        return months

    def process_data(self, **kwargs):
        table_id = kwargs['table']
        div_element = self._find_element('div', attrs={'id': table_id})
        table_elements = div_element.find_all('table', attrs={'class', 'columns'})

        data = pd.DataFrame(columns=['Type', 'Player Name', 'Player Reference', 'Value'])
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

    def __init__(self, league, season_end_year, **kwargs):
        self._check_league(league, season_end_year)

        self._endpoint = f'leagues/{league}_{season_end_year}_leaders.html'
        self._response = LeadersResponse
        self._table = LeaguesTables.LEADERS
        self._output = kwargs.get('output', self._calling_directory())
        super().__init__()

        load = kwargs.get('load', False)
        save = kwargs.get('save', False)
        rewrite = kwargs.get('rewrite', False)

        self.get_request(load, save, rewrite)
