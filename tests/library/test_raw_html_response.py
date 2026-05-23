import pytest

from brws.library.errors import InvalidTableName
from brws.library.rawHtmlResponse import (
  RawHtmlResponse,
  RawHtmlResponseMultiTable,
  RawHtmlResponseSingleTable,
)
from brws.library.Row import Row


class _ConcreteResponse(RawHtmlResponse):
  """Minimal RawHtmlResponse subclass for exercising the base class."""

  def process_data(self, **kwargs):
    return None


def _build_response(content: str) -> _ConcreteResponse:
  return _ConcreteResponse(content=content, endpoint='endpoint/x.html')


# ---------------------------------------------------------------------------
# RawHtmlResponse base class
# ---------------------------------------------------------------------------
class TestRawHtmlResponseInit:
  def test_empty_content_is_rejected(self):
    with pytest.raises(ValueError, match="Empty content for endpoint 'endpoint/x.html'"):
      _build_response('')


class TestFindTable:
  HTML = """
  <html><body>
    <table id='t1'><tbody><tr><td>a</td></tr></tbody></table>
    <table id='t2'><tbody><tr><td>b</td></tr></tbody></table>
  </body></html>
  """

  def test_returns_table_with_matching_id(self):
    response = _build_response(self.HTML)
    table = response._find_table('t2')
    assert table.tag == 'table'
    assert table.get('id') == 't2'

  def test_raises_when_table_not_found(self):
    response = _build_response(self.HTML)
    with pytest.raises(InvalidTableName, match='Table name nope is invalid'):
      response._find_table('nope')


class TestExcludeRowsQuery:
  def test_default_excludes_thead(self):
    query = _build_response('<html></html>')._exclude_rows_query()
    assert query == ".//tbody/tr[not(contains(@class, 'thead'))]"

  def test_custom_classes_are_or_joined(self):
    query = _build_response('<html></html>')._exclude_rows_query(
        ['thead', 'partial']
    )
    assert query == (
        ".//tbody/tr[not(contains(@class, 'thead') or "
        "contains(@class, 'partial'))]"
    )


# ---------------------------------------------------------------------------
# RawHtmlResponseSingleTable
# ---------------------------------------------------------------------------
class _PlayerRow(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Player', "td[@data-stat='player']"),
        ('PTS', "td[@data-stat='pts']"),
    ]


class _PlayerResponse(RawHtmlResponseSingleTable):
  rowClass = _PlayerRow


SINGLE_TABLE_HTML = """
<html><body><table id='roster'>
  <tbody>
    <tr class='thead'><th>header</th><th>header</th></tr>
    <tr><td data-stat='player'>Alice</td><td data-stat='pts'>30</td></tr>
    <tr><td data-stat='player'>Bob</td><td data-stat='pts'>20</td></tr>
  </tbody>
</table></body></html>
"""


class TestSingleTableResponse:
  def test_processes_rows_and_skips_thead(self):
    response = _PlayerResponse(content=SINGLE_TABLE_HTML, endpoint='x')
    df = response.process_data(table='roster')
    assert list(df.columns) == ['Player', 'PTS']
    assert df['Player'].tolist() == ['Alice', 'Bob']
    assert df['PTS'].tolist() == ['30', '20']

  def test_unknown_table_id_raises(self):
    response = _PlayerResponse(content=SINGLE_TABLE_HTML, endpoint='x')
    with pytest.raises(InvalidTableName):
      response.process_data(table='missing')


# ---------------------------------------------------------------------------
# RawHtmlResponseMultiTable
# ---------------------------------------------------------------------------
class _TwoTableResponse(RawHtmlResponseMultiTable):
  rowClasses = {'roster_a': _PlayerRow, 'roster_b': _PlayerRow}


MULTI_TABLE_HTML = """
<html><body>
  <table id='roster_a'><tbody>
    <tr><td data-stat='player'>Alpha</td><td data-stat='pts'>10</td></tr>
  </tbody></table>
  <table id='roster_b'><tbody>
    <tr><td data-stat='player'>Beta</td><td data-stat='pts'>12</td></tr>
  </tbody></table>
</body></html>
"""


class TestMultiTableResponse:
  def test_returns_dataframe_per_requested_table(self):
    response = _TwoTableResponse(content=MULTI_TABLE_HTML, endpoint='x')
    data = response.process_data(tables=['roster_a', 'roster_b'])

    assert set(data.keys()) == {'roster_a', 'roster_b'}
    assert data['roster_a']['Player'].tolist() == ['Alpha']
    assert data['roster_b']['Player'].tolist() == ['Beta']
