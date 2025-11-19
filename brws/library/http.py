from copy import deepcopy
from typing import Any, Dict, Optional, Type

import requests

from brws.library.rawHtmlResponse import RawHtmlResponse
from brws.library.storage import Storage
from brws.library.to_dataframe import remove_comments

Response = RawHtmlResponse


class HTTP:
  __BASE_URL = 'https://www.basketball-reference.com/'
  __DEFAULT_TIMEOUT = 10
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
    self._request_options: Dict[str, Any] = self._build_request_options(
        kwargs.get('request_options')
    )

  def fetched(self) -> bool:
    return self._fetched

  def _build_request_options(
      self, user_options: Optional[Dict[str, Any]]
  ) -> Dict[str, Any]:
    default_options: Dict[str, Any] = {'timeout': self.__DEFAULT_TIMEOUT}
    if not user_options:
      return default_options
    merged = deepcopy(default_options)
    merged.update(user_options)
    return merged

  def _get_request(self, save: bool) -> str:
    response = requests.get(url=self._url, **self._request_options)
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
