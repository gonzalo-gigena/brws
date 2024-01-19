import requests

from brs.library.response import Response
from brs.library.debug.debug import DEBUG
from brs.library.to_dataframe import remove_comments


class HTTP:
    __BASE_URL = 'https://www.basketball-reference.com/{endpoint}'

    def __init__(self, endpoint, response):
        self._endpoint = endpoint
        self._fetched = False
        self._response = response or Response
        self._data = None
        self._url = self.__BASE_URL.format(endpoint=self._endpoint)
        self._debug = DEBUG(self._endpoint.lower())

    def fetched(self):
        return self._fetched
    
    def _write_request(self):
        response = requests.get(url=self._url)
        response.raise_for_status()
        content = remove_comments(response.content)
        self._debug.save_content(content)
        self._fetched = True
        return content
    
    def _load_request(self):
        content = self._debug.get_content()
        if not content:
            content = self._write_request()
        return content

    def _send_request(self, rewrite):
        content = None
        if rewrite:
            content = self._write_request()
        else:
            content = self._load_request()
        self._response = self._response(content=content, url=self._url)