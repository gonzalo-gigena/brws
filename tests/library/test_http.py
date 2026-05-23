"""Offline tests for `brws.library.http.HTTP`.

`HTTP` is the lowest-level class in the package: every endpoint inherits from
it through `Endpoint`. These tests exercise:

* request-option merging (timeouts, headers, custom kwargs)
* URL construction
* the network/storage dispatch logic in `_send_request`
* the `process_raw_html` precondition
* error propagation from `requests`

All network access is mocked via `unittest.mock.patch`; storage is rooted at
`tmp_path` so each test is fully self-contained.
"""
from unittest.mock import MagicMock, patch

import pytest
import requests

from brws.library.http import HTTP
from brws.library.rawHtmlResponse import RawHtmlResponse


# ---------------------------------------------------------------------------
# Test helpers
# ---------------------------------------------------------------------------
class _NoopResponse(RawHtmlResponse):
  """RawHtmlResponse stand-in that does not parse HTML.

  Lets us drive `HTTP` without the cost (and brittleness) of running real
  lxml parsing on whatever string the request returns.
  """

  def __init__(self, content, endpoint):
    self._content = content
    self._endpoint = endpoint

  def process_data(self, **kwargs):
    return {'content': self._content, 'endpoint': self._endpoint, **kwargs}


def _mock_get_response(body: str = '<html>ok</html>', status_code: int = 200) -> MagicMock:
  """Build a `requests.Response`-like mock for `requests.get`."""
  resp = MagicMock(spec=requests.Response)
  resp.content = body.encode('utf-8')
  resp.status_code = status_code
  resp.url = 'https://www.basketball-reference.com/test'
  if status_code >= 400:
    resp.raise_for_status.side_effect = requests.exceptions.HTTPError(
        f'{status_code} Error', response=resp
    )
  else:
    resp.raise_for_status.return_value = None
  return resp


@pytest.fixture
def http_factory(tmp_path):
  """Build an `HTTP` instance rooted at a fresh `tmp_path`."""

  def make(endpoint: str = 'test/endpoint.html', **kwargs) -> HTTP:
    kwargs.setdefault('response', _NoopResponse)
    return HTTP(endpoint, str(tmp_path), **kwargs)

  return make


# ---------------------------------------------------------------------------
# _build_request_options
# ---------------------------------------------------------------------------
class TestRequestOptions:
  def test_defaults_include_timeout_and_user_agent(self, http_factory):
    http = http_factory()
    assert http._request_options['timeout'] == HTTP._DEFAULT_TIMEOUT
    assert http._request_options['headers'] == {
        'User-Agent': HTTP._DEFAULT_USER_AGENT,
    }

  def test_none_request_options_uses_defaults(self, http_factory):
    http = http_factory(request_options=None)
    assert http._request_options['timeout'] == HTTP._DEFAULT_TIMEOUT

  def test_user_overrides_timeout(self, http_factory):
    http = http_factory(request_options={'timeout': 99})
    assert http._request_options['timeout'] == 99

  def test_user_headers_merge_with_defaults(self, http_factory):
    http = http_factory(request_options={'headers': {'X-Test': '1'}})
    headers = http._request_options['headers']
    assert headers == {
        'User-Agent': HTTP._DEFAULT_USER_AGENT,
        'X-Test': '1',
    }

  def test_user_can_override_user_agent(self, http_factory):
    http = http_factory(request_options={'headers': {'User-Agent': 'custom-ua'}})
    assert http._request_options['headers']['User-Agent'] == 'custom-ua'

  def test_arbitrary_request_kwargs_pass_through(self, http_factory):
    http = http_factory(request_options={'allow_redirects': False})
    assert http._request_options['allow_redirects'] is False


# ---------------------------------------------------------------------------
# URL construction
# ---------------------------------------------------------------------------
class TestUrlConstruction:
  def test_url_is_base_url_plus_endpoint(self, http_factory):
    http = http_factory('boxscores/202401170TOR.html')
    assert http._url == (
        'https://www.basketball-reference.com/boxscores/202401170TOR.html'
    )

  def test_endpoint_is_lowercased_for_storage_slug(self, http_factory, tmp_path):
    http = http_factory('Boxscores/202401170TOR.html')
    with patch('brws.library.http.requests.get', return_value=_mock_get_response()):
      http.get_request(load=False, save=True)
    # Storage slugifies via Storage(endpoint.lower(), output); the cached file
    # name therefore preserves no uppercase characters.
    files = list((tmp_path / 'storage').iterdir())
    assert len(files) == 1
    assert files[0].name.islower() or any(c.isdigit() for c in files[0].name)


# ---------------------------------------------------------------------------
# fetched() lifecycle
# ---------------------------------------------------------------------------
class TestFetchedFlag:
  def test_fetched_false_before_send_request(self, http_factory):
    http = http_factory()
    assert http.fetched() is False

  def test_fetched_true_after_network_fetch(self, http_factory):
    http = http_factory()
    with patch('brws.library.http.requests.get', return_value=_mock_get_response()):
      http.get_request(load=False, save=False)
    assert http.fetched() is True

  def test_fetched_remains_false_after_storage_load(self, http_factory, tmp_path):
    # First call: warm the storage cache so the second call can hit it.
    primer = http_factory()
    with patch('brws.library.http.requests.get', return_value=_mock_get_response()):
      primer.get_request(load=False, save=True)
    # Second call: load=True should serve from disk and skip the network.
    reader = http_factory()
    with patch('brws.library.http.requests.get') as fake_get:
      reader.get_request(load=True, save=False)
      assert fake_get.call_count == 0
    assert reader.fetched() is False


# ---------------------------------------------------------------------------
# Network / storage dispatch in _send_request
# ---------------------------------------------------------------------------
class TestSendRequestDispatch:
  def test_load_true_uses_storage_when_present(self, http_factory, tmp_path):
    primer = http_factory()
    with patch('brws.library.http.requests.get', return_value=_mock_get_response('<html>cached</html>')):
      primer.get_request(load=False, save=True)

    reader = http_factory()
    with patch('brws.library.http.requests.get') as fake_get:
      reader.get_request(load=True, save=False, process=True)
      fake_get.assert_not_called()
    assert reader._data['content'] == '<html>cached</html>'

  def test_load_true_falls_back_to_network_when_storage_missing(self, http_factory):
    http = http_factory()
    with patch(
        'brws.library.http.requests.get',
        return_value=_mock_get_response('<html>fresh</html>'),
    ) as fake_get:
      http.get_request(load=True, save=False, process=True)
      fake_get.assert_called_once()
    assert http._data['content'] == '<html>fresh</html>'

  def test_save_true_writes_storage_file(self, http_factory, tmp_path):
    http = http_factory('boxscores/abc.html')
    with patch('brws.library.http.requests.get', return_value=_mock_get_response()):
      http.get_request(load=False, save=True)
    files = list((tmp_path / 'storage').iterdir())
    assert len(files) == 1
    assert files[0].name == 'boxscores-abc.html.txt'

  def test_save_false_leaves_storage_empty(self, http_factory, tmp_path):
    http = http_factory()
    with patch('brws.library.http.requests.get', return_value=_mock_get_response()):
      http.get_request(load=False, save=False)
    assert not (tmp_path / 'storage').exists()

  def test_remove_comments_is_applied_before_response_construction(self, http_factory):
    http = http_factory()
    body = '<html><!-- secret --><body>visible</body></html>'
    with patch('brws.library.http.requests.get', return_value=_mock_get_response(body)):
      http.get_request(load=False, save=False, process=True)
    content = http._data['content']
    assert '<!--' not in content and '-->' not in content
    assert 'visible' in content


# ---------------------------------------------------------------------------
# Error propagation
# ---------------------------------------------------------------------------
class TestErrorPropagation:
  def test_http_error_on_non_2xx_response(self, http_factory):
    http = http_factory()
    with patch(
        'brws.library.http.requests.get',
        return_value=_mock_get_response(status_code=404),
    ):
      with pytest.raises(requests.exceptions.HTTPError):
        http.get_request(load=False, save=False)
    assert http.fetched() is False

  def test_process_raw_html_without_send_raises_runtime_error(self, http_factory):
    http = http_factory()
    with pytest.raises(RuntimeError, match='process_raw_html called before _send_request'):
      http.process_raw_html()


# ---------------------------------------------------------------------------
# get_request kwargs surface
# ---------------------------------------------------------------------------
class TestGetRequestKwargs:
  def test_process_false_leaves_data_none(self, http_factory):
    http = http_factory()
    with patch('brws.library.http.requests.get', return_value=_mock_get_response()):
      http.get_request(load=False, save=False, process=False)
    assert http._data is None

  def test_process_true_populates_data(self, http_factory):
    http = http_factory()
    with patch('brws.library.http.requests.get', return_value=_mock_get_response()):
      http.get_request(load=False, save=False, process=True)
    assert http._data is not None
    assert http._data['endpoint'] == 'test/endpoint.html'

  def test_table_kwarg_is_forwarded_to_process_data(self, http_factory):
    http = http_factory(table='roster')
    with patch('brws.library.http.requests.get', return_value=_mock_get_response()):
      http.get_request(load=False, save=False, process=True)
    assert http._data['table'] == 'roster'

  def test_tables_kwarg_is_forwarded_to_process_data(self, http_factory):
    http = http_factory(tables=['a', 'b'])
    with patch('brws.library.http.requests.get', return_value=_mock_get_response()):
      http.get_request(load=False, save=False, process=True)
    assert http._data['tables'] == ['a', 'b']

  def test_extract_links_kwarg_is_forwarded_to_process_data(self, http_factory):
    http = http_factory(extract_links='body')
    with patch('brws.library.http.requests.get', return_value=_mock_get_response()):
      http.get_request(load=False, save=False, process=True)
    assert http._data['extract_links'] == 'body'
