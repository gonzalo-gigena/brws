import lxml.html
import pytest

from brws.library.Row import Row


def _tr(html: str):
  """Parse an HTML snippet into the ``<tr>`` element used by `Row`."""
  return lxml.html.fragment_fromstring(html)


# ---------------------------------------------------------------------------
# Default `to_dict` dispatch
# ---------------------------------------------------------------------------
class TextRow(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Name', "td[@data-stat='name']"),
        ('Empty', "td[@data-stat='empty']"),
        ('Missing', "td[@data-stat='missing']"),
    ]


class AttrRow(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Href', "td[@data-stat='link']/a", 'href'),
        ('Id', "td[@data-stat='link']/a", 'id'),
        ('MissingAttr', "td[@data-stat='link']/a", 'no-such-attr'),
    ]


class SingleCallableRow(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Length', "td[@data-stat='name']", lambda el: len(el.text_content())),
        ('NoneCase', "td[@data-stat='nope']", lambda el: 'unreached'),
    ]


class MultiCallableRow(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        (
            'AllNames',
            "td[@data-stat='name']",
            lambda elems: [e.text_content() for e in elems],
        ),
    ]


class TestTextDispatch:
  def test_extracts_text_content(self):
    row = TextRow(_tr("<tr><td data-stat='name'>Hello</td></tr>"))
    assert row.to_dict()['Name'] == 'Hello'

  def test_returns_none_when_element_text_is_empty(self):
    row = TextRow(_tr(
        "<tr><td data-stat='name'>x</td><td data-stat='empty'></td></tr>",
    ))
    assert row.to_dict()['Empty'] is None

  def test_returns_none_when_element_missing(self):
    row = TextRow(_tr("<tr><td data-stat='name'>x</td></tr>"))
    assert row.to_dict()['Missing'] is None


class TestAttributeDispatch:
  def test_returns_attribute_value(self):
    row = AttrRow(_tr(
        "<tr><td data-stat='link'><a id='link1' href='/a.html'>x</a></td></tr>",
    ))
    out = row.to_dict()
    assert out['Href'] == '/a.html'
    assert out['Id'] == 'link1'

  def test_returns_none_when_attribute_absent(self):
    row = AttrRow(_tr(
        "<tr><td data-stat='link'><a href='/a.html'>x</a></td></tr>",
    ))
    assert row.to_dict()['MissingAttr'] is None


class TestCallableDispatch:
  def test_single_match_passes_element_to_callable(self):
    row = SingleCallableRow(_tr("<tr><td data-stat='name'>Hello</td></tr>"))
    assert row.to_dict()['Length'] == len('Hello')

  def test_multiple_matches_pass_list_to_callable(self):
    row = MultiCallableRow(_tr(
        "<tr><td data-stat='name'>A</td><td data-stat='name'>B</td></tr>",
    ))
    assert row.to_dict()['AllNames'] == ['A', 'B']

  def test_no_matches_returns_none_without_invoking_callable(self):
    row = SingleCallableRow(_tr("<tr><td data-stat='name'>Hello</td></tr>"))
    assert row.to_dict()['NoneCase'] is None


class TestColumnsContract:
  def test_base_class_columns_raises(self):
    class Bare(Row):
      def __init__(self):
        self.html = None
    with pytest.raises(NotImplementedError):
      Bare().columns

  def test_to_dict_preserves_column_order(self):
    row = TextRow(_tr("<tr><td data-stat='name'>Hi</td></tr>"))
    assert list(row.to_dict()) == ['Name', 'Empty', 'Missing']
