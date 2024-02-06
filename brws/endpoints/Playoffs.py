import pandas as pd

from brws.library.response import Response
from brws.library.endpoint import Endpoint


class PlayoffsResponse(Response):
    def load_table(self, table_id, extract_links=None):
        data = pd.DataFrame(columns=['Game Reference', 'Series'])
        table_element = self._find_element('table', {'id': table_id})
        table_body = table_element.find('tbody')
        tr_elements = table_body.find_all('tr')
        # Iterate through each round and extract information
        for i in range(len(tr_elements) - 1):
            current_tr = tr_elements[i]
            next_tr = tr_elements[i + 1]
            if current_tr.get('class') is None and next_tr.get('class') == ['toggleable']:
                new_rows = []
                series = current_tr.find('span', class_='tooltip opener').text.strip()

                # Extract game reference
                games = next_tr.find_all('tr')
                for game in games:
                    href = game.find('a')['href']
                    game_reference = href.replace('.', '/').split('/')[2]
                    new_row = {
                        'Game Reference': game_reference,
                        'Series': series
                    }
                    new_rows.append(new_row)
                data = pd.concat([data, pd.DataFrame(new_rows)], ignore_index=True)
        return data


class Playoffs(Endpoint):

    def __init__(self, league, season_end_year, **kwargs):
        self._check_league(league, season_end_year)

        self._endpoint = f'playoffs/{league}_{season_end_year}.html'
        self._response = PlayoffsResponse
        self._table = 'all_playoffs'
        self._output = kwargs.get('output', self._calling_directory())
        super().__init__()

        load = kwargs.get('load', False)
        save = kwargs.get('save', False)
        rewrite = kwargs.get('rewrite', False)

        self.get_request(load, save, rewrite)
