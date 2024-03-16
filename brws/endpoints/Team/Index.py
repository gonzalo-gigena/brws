import pandas as pd

from brws.endpoints.Team.Rows import IndexRow
from brws.library.endpoint import Endpoint
from brws.library.response import Responsev2

class IndexResponse(Responsev2):
    def process_data(self, **kwargs):
        rows=[]
        table_id = kwargs['table']
        
        table_element = self._find_elements(self._table_query(table_id))[0]
        trs = table_element.xpath(self._exclude_rows_query())
        for tr in trs:
            rows.append(IndexRow(tr).to_dict())
        return pd.DataFrame(data=rows)
class Index(Endpoint):

    def __init__(self, team, **kwargs):
        self._check_team(team)

        super().__init__(
            f'teams/{team}',
            kwargs.get('output', self._calling_directory()),
            response = IndexResponse,
            table = team
        )

        self.get_request(**kwargs)
