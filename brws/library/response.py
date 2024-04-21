from bs4 import BeautifulSoup
import lxml.html

from brws.library.constants import REMOVE_DEFAULT
from brws.library.to_dataframe import convert_to_df

class Response:
    def __init__(self, content, endpoint):
        self._content = content
        self._endpoint = endpoint

    def _find_elements(self, elem_type, attrs):
        soup = BeautifulSoup(self._content, 'html.parser')
        elem = soup.find_all(elem_type, attrs=attrs)
        return elem

    def _find_element(self, elem_type, attrs):
        soup = BeautifulSoup(self._content, 'html.parser')
        elem = soup.find(elem_type, attrs=attrs)
        return elem

    def _load_table(self, table_id, extract_links=None):
        table_element = self._find_element('table', {'id': table_id})

        df_table = convert_to_df(table_element, extract_links, remove_headers=REMOVE_DEFAULT)
        return df_table

    def _load_tables(self, tables):
        data = {}
        for table_id in tables:
            try:
                df_table = self._load_table(table_id)
                data[table_id.value] = df_table
            except Exception as e:
                # Handle specific exceptions if needed
                print(f'Error loading table {table_id.value}: {e}')
        return data

    def process_data(self, **kwargs):
        if 'table' in kwargs:
            return self._load_table(kwargs['table'], kwargs['extract_links'])
        return self._load_tables(kwargs['tables'])

class Responsev2():
    def __init__(self, content, endpoint):
        self._content = content
        self._endpoint = endpoint

    def _find_elements(self, query):
        html = lxml.html.fromstring(self._content)
        element = html.xpath(query)
        return element

    def _to_string(self, elem):
        return lxml.html.tostring(elem).decode()
    
    def _table_query(self, table_id):
        return f"//table[@id='{table_id}']"

    def _exclude_rows_query(self, exclude=None):
        exclude_classes = exclude or ['thead']
        return ".//tbody/tr[not(" + " or ".join(f"contains(@class, '{c}')" for c in exclude_classes) + ")]"

    def _rows_query(self):
        return ".//tbody//tr"
