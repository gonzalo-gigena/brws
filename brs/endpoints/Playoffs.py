from brs.endpoints.types_ import Leagues
from brs.library.http import HTTP, Response
import pandas as pd


class PlayoffsResponse(Response):
    def load_tables(self):
        data = pd.DataFrame(columns=['Game Reference', 'Series'])
        playoffs_table = self._find_element('table', {'id': 'all_playoffs'})
        tbody = playoffs_table.find('tbody')
        tr_elements = tbody.find_all('tr')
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


class Playoffs(HTTP):
    def __init__(self, league, season_end_year):
        self._response = PlayoffsResponse
        self._endpoint = 'playoffs/{league}_{season_end_year}.html'.format(
            league=league,
            season_end_year=season_end_year
        )

        self.get_request()

    def get_request(self):
        self.send_request()
        self.__load_response()

    def __load_response(self):
        self._data = self._response.load_tables()

    def get_data(self):
        return self._data

