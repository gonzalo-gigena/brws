import pandas as pd
import lxml.html

from brws.endpoints.League.Rows import IndexRow
from brws.endpoints.League.Tables import LeaguesTables
from brws.library.endpoint import Endpoint
from brws.library.response import Responsev2

class IndexResponse(Responsev2):
    def process_data(self, **kwargs):
        rows = []
        table_id = kwargs['table']
        """
            For some reason when a table contains only <tr> elements
            the browser adds the <tbody> and <theader>, therefore when you see
            the HTML in the browser those tags appear, but when you fetch it 
            they don't.
        """
        table_element = self._find_elements(self._table_query(table_id))[0]
        trs = table_element.xpath(".//tr[not(contains(@class, 'thead'))]")
        for tr in trs:
            rows.append(IndexRow(tr).to_dict())

        return pd.DataFrame(data=rows)

class Index(Endpoint):

    def __init__(self, **kwargs):
        super().__init__(
            'leagues',
            kwargs.get('output', self._calling_directory()),
            response = IndexResponse,
            table = LeaguesTables.INDEX
        )

        self.get_request(**kwargs)
