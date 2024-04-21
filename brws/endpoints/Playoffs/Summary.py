import pandas as pd

from brws.endpoints.Playoffs.Tables import SummaryTables
from brws.library.response import Response
from brws.library.endpoint import Endpoint


class SummaryResponse(Response):
    def process_data(self, **kwargs):
        tables = kwargs['tables']
        data = pd.DataFrame(columns=['Game Reference', 'Series'])
        for table_id in tables:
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
                        a_element = game.find('a') # During Playoffs not all games are ava
                        if a_element:
                            href = a_element['href']
                            game_reference = href.replace('.', '/').split('/')[2]
                            new_row = {
                                'Game Reference': game_reference,
                                'Series': series
                            }
                            new_rows.append(new_row)
                    data = pd.concat([data, pd.DataFrame(new_rows)], ignore_index=True)
        return data


class Summary(Endpoint):

    def __init__(self, league, season_end_year, **kwargs):
        self._check_league(league, season_end_year)

        super().__init__(
            f'playoffs/{league}_{season_end_year}.html',
            kwargs.get('output', self._calling_directory()),
            response = SummaryResponse,
            tables = SummaryTables
        )

        self.get_request(**kwargs)
