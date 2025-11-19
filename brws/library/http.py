from typing import Any, Optional, Type

import requests

from brws.library.rawHtmlResponse import RawHtmlResponse
from brws.library.storage import Storage
from brws.library.to_dataframe import remove_comments


class HTTP:
  __BASE_URL = 'https://www.basketball-reference.com/'
  _data: Any = None

  def __init__(
      self,
      endpoint: str,
      output: str,
      **kwargs: Any,
  ) -> None:
    self._endpoint: str = endpoint
    self._url: str = self.__BASE_URL + self._endpoint
    self._storage: Storage = Storage(self._endpoint.lower(), output)
    self._fetched: bool = False
    self._extract_links: Optional[str] = kwargs.get('extract_links')
    self._response_cls: Type[Response] = kwargs.get('response', Response)
    self._response: Optional[Response] = None
    self._table: Optional[str] = kwargs.get('table')
    self._tables: Optional[Any] = kwargs.get('tables')

  def fetched(self) -> bool:
    return self._fetched

  def _get_request(self, save: bool) -> str:
    response = requests.get(url=self._url, timeout=10)
    response.raise_for_status()
    content: str = remove_comments(response.content)
    if save:
      self._storage.save(content, self._url)
    self._fetched = True
    return content

  def _load_request(self) -> str:
    return self._storage.get(self._url)

  def _send_request(self, save: bool, rewrite: bool) -> None:
    if rewrite:
      content = self._get_request(save)
    else:
      content = self._load_request()
    self._response = self._response_cls(content=content, endpoint=self._endpoint)

  def process_raw_html(self) -> None:
    # depending on the type of endpoint either table or tables is None
    self._data = self._response.process_data(
        table=self._table, tables=self._tables, extract_links=self._extract_links
    )

  def get_request(self, **kwargs: Any) -> None:
    process: bool = kwargs.get('process', False)
    save: bool = kwargs.get('save', True)
    rewrite: bool = kwargs.get('rewrite', False)
    self._send_request(save, rewrite)
    if process:
      self.process_raw_html()
