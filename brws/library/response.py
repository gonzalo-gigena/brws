from bs4 import BeautifulSoup

from brws.library.constants import REMOVE_DEFAULT
from brws.library.to_dataframe import convert_to_df

class Response:
    def __init__(self, content, url):
        self._content = content
        self._url = url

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
