from bs4 import BeautifulSoup
import requests

from brs.library.debug.debug import DEBUG
from brs.library.to_dataframe import convert_to_df, remove_comments


class Response:
    def __init__(self, content, url, config):
        self._content = content
        self._url = url
        self._config = config

    def _find_tables(self, table_id):
        soup = BeautifulSoup(self._content, 'html.parser')
        tables = soup.find_all('table', id=table_id)
        return tables

    def load_table(self, table_id):
        soup = BeautifulSoup(self._content, 'html.parser')
        table = soup.find('table', id=table_id)

        df_table = convert_to_df(table, self._config[table_id.value])
        return df_table

    def load_tables(self, tables):
        data = {}
        for table_id in tables:
            try:
                df_table = self.load_table(table_id)
                data[table_id.name] = df_table
            except Exception as e:
                # Handle specific exceptions if needed
                print(f"Error loading table {table_id.name}: {e}")
        return data


class HTTP:
    __base_url = 'https://www.basketball-reference.com/{endpoint}'
    _data = {}
    _response = Response
    _endpoint = None
    _config= None

    def send_request(self):
        url = self.__base_url.format(endpoint=self._endpoint)

        debug = DEBUG(self._endpoint.lower(), {}, url)
        content = debug.get_content()

        if not content:
            try:
                response = requests.get(url=url)
                url = response.url
                response.raise_for_status()
                content = remove_comments(response.content)
                debug.save_content(content)
            except requests.RequestException as e:
                # Handle request exceptions
                print(f"Request error: {e}")

        self._response = self._response(content=content, url=url, config=self._config)
