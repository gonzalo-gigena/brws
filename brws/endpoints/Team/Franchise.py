import pandas as pd

from brws.endpoints.Team.Rows import FranchiseRow
from brws.endpoints.Team.Tables import TeamFranchisesTables
from brws.library.endpoint import Endpoint
from brws.library.response import Responsev2


class FranchiseResponse(Responsev2):
    def process_data(self, **kwargs):
        rows = []
        tables = kwargs['tables']
        for table_id in tables:

            table_element = self._find_elements(self._table_query(table_id))[0]
            trs = table_element.xpath(self._exclude_rows_query())
            active = 'active' in table_element.get('id')
            for tr in trs:
                rows.append(FranchiseRow(tr).to_dict(active))
            
        return pd.DataFrame(data=rows)


class Franchises(Endpoint):

    def __init__(self, **kwargs):

        super().__init__(
            f'teams',
            kwargs.get('output', self._calling_directory()),
            response = FranchiseResponse,
            tables = TeamFranchisesTables
        )

        self.get_request(**kwargs)
