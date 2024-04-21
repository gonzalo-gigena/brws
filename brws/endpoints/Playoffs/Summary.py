import pandas as pd

from brws.endpoints.Playoffs.Tables import SummaryTables
from brws.library.response import Responsev2
from brws.library.endpoint import Endpoint

class SummaryResponse(Responsev2):
    def __get_series(self, table_element):
        data = pd.DataFrame(columns=['Game Reference', 'Series'])
        trs = table_element.xpath(self._exclude_rows_query([]))
        # Iterate through each round and extract information
        for i in range(len(trs) - 1):
            current_tr = trs[i]
            next_tr = trs[i + 1]
            if current_tr.get('class') is None and next_tr.get('class') == 'toggleable':
                new_rows = []
                series = current_tr.xpath('.//span[@class="tooltip opener"]')[0].text_content()
                # Extract game reference
                games = next_tr.xpath('.//tr')
                for game in games:
                    a_element =  game.xpath('.//a')
                    print(a_element)
                    if a_element:
                        game_reference = a_element[0].get('href').replace('.', '/').split('/')[2]
                        new_row = {
                            'Game Reference': game_reference,
                            'Series': series
                        }
                        new_rows.append(new_row)
                data = pd.concat([data, pd.DataFrame(new_rows)], ignore_index=True)
        return data
        
    def process_data(self, **kwargs):
        data = {}
        tables = kwargs['tables']
        for table_id in tables:
            table_element = self._find_elements(self._table_query(table_id))[0]
            if table_id == SummaryTables.SERIES:
                data[table_id] = self.__get_series(table_element)
                continue
            """
                rows = []
                trs = table_element.xpath(self._exclude_rows_query())
                
                for tr in trs:
                    rows.append(Row(tr).to_dict())
                
                df = pd.DataFrame(data=rows)
                data[table_id] = df
            """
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
