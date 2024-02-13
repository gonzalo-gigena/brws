import requests

from brws.library.response import Response
from brws.library.storage import Storage
from brws.library.to_dataframe import remove_comments


class HTTP:
    __BASE_URL = 'https://www.basketball-reference.com/'
    _data = None

    def __init__(self, endpoint, output, **kwargs):
        self._endpoint = endpoint
        self._url = self.__BASE_URL + self._endpoint
        self._storage = Storage(self._endpoint.lower(), output)
        self._fetched = False
        self._extract_links = kwargs.get('extract_links', None)
        self._response = kwargs.get('response', Response)
        self._table = kwargs.get('table', None)
        self._tables = kwargs.get('tables', None)

    def fetched(self):
        return self._fetched

    def _get_request(self, save):
        response = requests.get(url=self._url, timeout=10)
        print(self._url)
        response.raise_for_status()
        content = remove_comments(response.content)
        if save: self._storage.save(content)
        self._fetched = True
        return content

    def _load_request(self, save):
        content = self._storage.get()
        if not content:
            content = self._get_request(save)
        return content

    def _send_request(self, save, rewrite):
        content = None
        if rewrite:
            content = self._get_request(save)
        else:
            content = self._load_request(save)
        self._response = self._response(content=content, url=self._url)

    def load(self):
        if self._table is None and self._tables is None:
            self._data = self._response.process_data()
        elif self._table is not None:
            self._data = self._response.process_data(table=self._table, extract_links=self._extract_links)
        else:
            self._data = self._response.process_data(tables=self._tables)

    def get_request(self, **kwargs):
        load = kwargs.get('load', False)
        save = kwargs.get('save', True)
        rewrite = kwargs.get('rewrite', False)
        self._send_request(save, rewrite)
        if load:
            self.load()
