import requests
import os
import inspect 

from brws.library.response import Response
from brws.library.storage import Storage
from brws.library.to_dataframe import remove_comments


class HTTP:
    __BASE_URL = 'https://www.basketball-reference.com/{endpoint}'

    def __init__(self, endpoint, response, output):
        self._output = output or self._calling_directory()
        self._endpoint = endpoint
        self._fetched = False
        self._response = response or Response
        self._data = None
        self._url = self.__BASE_URL.format(endpoint=self._endpoint)
        self._storage = Storage(self._endpoint.lower(), output=self._output)

    def fetched(self):
        return self._fetched
    
    def _write_request(self):
        response = requests.get(url=self._url)
        response.raise_for_status()
        content = remove_comments(response.content)
        self._storage.save(content)
        self._fetched = True
        return content
    
    def _load_request(self):
        content = self._storage.get()
        if not content:
            content = self._write_request()
        return content

    def _send_request(self, rewrite):
        content = self._write_request() if rewrite else self._load_request()
        self._response = self._response(content=content, url=self._url)

    def _calling_directory(self):
        calling_script_path = inspect.stack()[4].filename
        calling_directory = os.path.dirname(os.path.abspath(calling_script_path))
        return calling_directory