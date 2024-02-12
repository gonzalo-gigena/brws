import pandas as pd

from brws.library.response import Response
from brws.library.endpoint import Endpoint
from brws.library.utils import get_reference


class ByDateResponse(Response):

    def process_data(self, **kwargs):
        div_element = self._find_element('div', attrs={'class': 'game_summaries'})
        games = self._find_elements('div', attrs={'class': 'game_summary expanded nohover '})
        print(len(games))
        data = pd.DataFrame(columns=['Visitor','Visitor PTS','Home','Home PTS','Game Reference','OT'])
        if div_element:
            div_elements = div_element.find_all('div')

            rows = []
            for div in div_elements:
                table_element = div.find('table', attrs={'class', 'teams'})
                tr_elements = table_element.find_all('tr')
                firs_tr, second_tr = tr_elements[0], tr_elements[1]

                away_team = get_reference(firs_tr.find('td').a['href'])
                away_score = firs_tr.find('td', class_='right').text
                game_reference = get_reference(firs_tr.find('td', class_='right gamelink').a['href'])

                home_team = get_reference(second_tr.find('td').a['href'])
                home_score = second_tr.find('td', class_='right').text
                overtime = second_tr.find_all('td', class_='right')[1].text.strip()

                new_row = {
                    'Visitor': away_team,
                    'Visitor PTS': away_score,
                    'Home': home_team,
                    'Home PTS': home_score,
                    'Game Reference': game_reference,
                    'OT': 'OT' if overtime =='OT' else None
                }
                rows.append(new_row)
            data = pd.concat([data, pd.DataFrame(rows)], ignore_index=True)
        return data


class ByDate(Endpoint):

    def __init__(self, day, month, year, **kwargs):
        self._check_date(day, month, year)
        self._endpoint = f'boxscores/?month={month}&day={day}&year={year}'
        self._response = ByDateResponse
        self._output = kwargs.get('output', self._calling_directory())
        super().__init__()

        self.get_request(**kwargs)
