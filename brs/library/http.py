import requests

from brs.library.response import Response
from brs.library.debug.debug import DEBUG
from brs.library.to_dataframe import remove_comments


class HTTP:
    __base_url = 'https://www.basketball-reference.com/{endpoint}'
    _data = {}
    _response = Response
    _endpoint = None
    _fetched = False

    def fetched(self):
        return self._fetched

    def _send_request(self, rewrite):
        url = self.__base_url.format(endpoint=self._endpoint)
        debug = DEBUG(self._endpoint.lower(), url, rewrite)
        content = debug.get_content()
        try:
            if content is None or len(content) == 0:
                response = requests.get(url=url)
                url = response.url
                response.raise_for_status()
                self._fetched = True
                content = remove_comments(response.content)
                debug.save_content(content)

            self._response = self._response(content=content, url=url)

        except requests.RequestException as e:
            # Handle request exceptions
            print(f"Request error: {e}")