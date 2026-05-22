from typing import Any, Dict, Optional, Type

import requests

from brws.library.rawHtmlResponse import RawHtmlResponse
from brws.library.storage import Storage
from brws.library.to_dataframe import remove_comments


class HTTP:
  _BASE_URL = 'https://www.basketball-reference.com/'
  _DEFAULT_TIMEOUT = 10
  _DEFAULT_USER_AGENT = (
      'Mozilla/5.0 (compatible; brws/1.0; +https://github.com/gonzalo-gigena/brws)'
  )

  def __init__(
      self,
      endpoint: str,
      output: str,
      **kwargs: Any,
  ) -> None:
    self._endpoint: str = endpoint
    self._url: str = self._BASE_URL + self._endpoint
    self._storage: Storage = Storage(self._endpoint.lower(), output)
    self._fetched: bool = False
    self._extract_links: Optional[str] = kwargs.get('extract_links')
    self._response_cls: Type[RawHtmlResponse] = kwargs.get('response', RawHtmlResponse)
    self._response: Optional[RawHtmlResponse] = None
    self._table: Optional[str] = kwargs.get('table')
    self._tables: Optional[Any] = kwargs.get('tables')
    self._data: Any = None
    self._request_options: Dict[str, Any] = self._build_request_options(
        kwargs.get('request_options')
    )

  def fetched(self) -> bool:
    return self._fetched

  def _build_request_options(
      self, user_options: Optional[Dict[str, Any]]
  ) -> Dict[str, Any]:
    defaults: Dict[str, Any] = {
        'timeout': self._DEFAULT_TIMEOUT,
        'headers': {'User-Agent': self._DEFAULT_USER_AGENT},
    }
    if not user_options:
      return defaults
    merged: Dict[str, Any] = {**defaults, **user_options}
    user_headers = user_options.get('headers')
    if user_headers:
      merged['headers'] = {**defaults['headers'], **user_headers}
    return merged

  def _get_request(self, save: bool) -> str:
    response = requests.get(url=self._url, **self._request_options)
    response.raise_for_status()
    content: str = remove_comments(response.content)
    if save:
      self._storage.save(content, self._url)
    self._fetched = True
    return content

  def _load_request(self) -> Optional[str]:
    return self._storage.get(self._url)

  def _send_request(self, load: bool, save: bool) -> None:
    content = self._load_request() if load else None
    if not content:
      content = self._get_request(save)
    self._response = self._response_cls(content=content, endpoint=self._endpoint)

  def process_raw_html(self) -> None:
    if self._response is None:
      raise RuntimeError('process_raw_html called before _send_request')
    # depending on the type of endpoint either table or tables is None
    self._data = self._response.process_data(
        table=self._table, tables=self._tables, extract_links=self._extract_links
    )

  def get_request(self, **kwargs: Any) -> None:
    process: bool = kwargs.get('process', False)
    load: bool = kwargs.get('load', True)
    save: bool = kwargs.get('save', True)
    self._send_request(load, save)
    if process:
      self.process_raw_html()
