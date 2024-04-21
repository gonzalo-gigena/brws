import pandas as pd

from brws.endpoints.Coach.Rows import RecordRow
from brws.endpoints.Coach.Tables import CoachTables
from brws.library.response import Responsev2
from brws.library.endpoint import Endpoint

class SummaryResponse(Responsev2):
    def process_data(self, **kwargs):
        data = {}
        tables = kwargs['tables']

        for table_id in tables:
            rows = []
            table_element = self._find_elements(self._table_query(table_id))[0]
            trs = table_element.xpath(self._exclude_rows_query())
            rowClass = RecordRow #TODO
            for tr in trs:
                rows.append(rowClass(tr).to_dict())

            data[table_id] = pd.DataFrame(data=rows)

        return data

class Summary(Endpoint):
    def __init__(self, coach_reference, **kwargs):
        super().__init__(
            f'coaches/{coach_reference}.html',
            kwargs.get('output', self._calling_directory()),
            response = SummaryResponse,
            tables = CoachTables
        )

        self.get_request(**kwargs)
