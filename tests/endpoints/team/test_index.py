"""Offline tests for `brws.endpoints.Team.Index`.

Drives the production `IndexRow` and `IndexResponse` with a hand-rolled
HTML fragment so the suite stays fully offline and stable against
rate-limited basketball-reference.com.
"""
import lxml.html
import pytest

from brws.endpoints.Team.Index import Index, IndexResponse
from brws.endpoints.Team.Rows import IndexRow
from brws.endpoints.types_ import Leagues
from brws.library.errors import InvalidTeamAbbreviation


def _row_columns(row_cls):
  """Return just the column names declared by a `Row` subclass."""
  return [name for name, *_ in row_cls(html=None).columns]


def _tr(html: str):
  """Parse an HTML snippet into the row element used by `Row`."""
  return lxml.html.fragment_fromstring(html)


INDEX_COLUMNS = _row_columns(IndexRow)


# ---------------------------------------------------------------------------
# Schema sanity
# ---------------------------------------------------------------------------
def test_index_row_columns_match_documented_layout():
  assert INDEX_COLUMNS == [
      'Season', 'League', 'W', 'L', 'W/L%', 'Finish', 'SRS', 'Pace',
      'Rel Pace', 'ORtg', 'Rel ORtg', 'DRtg', 'Rel DRtg', 'Playoffs',
      'Coaches', 'Top Ws',
  ]


# ---------------------------------------------------------------------------
# IndexRow
# ---------------------------------------------------------------------------
INDEX_ROW_HTML = """
<tr>
  <th data-stat='season'><a>2022-23</a></th>
  <td data-stat='lg_id'><a>NBA</a></td>
  <td data-stat='wins'>43</td>
  <td data-stat='losses'>39</td>
  <td data-stat='win_loss_pct'>.524</td>
  <td data-stat='rank_team'>7</td>
  <td data-stat='srs'>0.85</td>
  <td data-stat='pace'>100.2</td>
  <td data-stat='pace_rel'>-0.6</td>
  <td data-stat='off_rtg'>114.5</td>
  <td data-stat='off_rtg_rel'>0.2</td>
  <td data-stat='def_rtg'>113.6</td>
  <td data-stat='def_rtg_rel'>-0.7</td>
  <td data-stat='rank_team_playoffs'>Lost W. Conf. 1st Rnd.</td>
  <td data-stat='coaches'>
    <a href='/coaches/hambida99c.html'>Darvin Ham</a>
  </td>
  <td data-stat='top_ws'>
    <a href='/players/d/davisan02.html'>Anthony Davis</a>
  </td>
</tr>
"""


class TestIndexRow:
  def test_extracts_scalar_fields(self):
    row = IndexRow(_tr(INDEX_ROW_HTML)).to_dict()
    assert row['Season'] == '2022-23'
    assert row['League'] == 'NBA'
    assert row['W'] == '43'
    assert row['L'] == '39'
    assert row['W/L%'] == '.524'
    assert row['Finish'] == '7'
    assert row['SRS'] == '0.85'
    assert row['Playoffs'] == 'Lost W. Conf. 1st Rnd.'

  def test_top_ws_returns_player_reference(self):
    assert IndexRow(_tr(INDEX_ROW_HTML)).to_dict()['Top Ws'] == 'davisan02'

  def test_extract_coaches_joins_references_with_commas(self, capsys):
    multi_coach_html = INDEX_ROW_HTML.replace(
        "<a href='/coaches/hambida99c.html'>Darvin Ham</a>",
        "<a href='/coaches/hambida99c.html'>Darvin Ham</a>"
        "<a href='/coaches/lue01.html'>Tyronn Lue</a>",
    )
    row = IndexRow(_tr(multi_coach_html)).to_dict()
    assert row['Coaches'] == 'hambida99c,lue01'
    # IndexRow.extract_coaches calls `print` on every <a>; consume it so it
    # does not leak into the test output, and assert the side effect is
    # accounted for (it is documented as TODO in Rows.py).
    captured = capsys.readouterr()
    assert "<a href=\"/coaches/hambida99c.html\">" in captured.out

  def test_missing_top_ws_returns_none(self):
    no_top_ws = INDEX_ROW_HTML.replace(
        "<td data-stat='top_ws'>\n    "
        "<a href='/players/d/davisan02.html'>Anthony Davis</a>\n  </td>",
        "<td data-stat='top_ws'></td>",
    )
    assert IndexRow(_tr(no_top_ws)).to_dict()['Top Ws'] is None


# ---------------------------------------------------------------------------
# IndexResponse
# ---------------------------------------------------------------------------
INDEX_RESPONSE_HTML = f"""
<html><body>
<table id='LAL'>
  <tbody>
    <tr class='thead'><th>header</th></tr>
    {INDEX_ROW_HTML}
  </tbody>
</table>
</body></html>
"""


class TestIndexResponse:
  def test_returns_dataframe_with_expected_schema(self):
    response = IndexResponse(content=INDEX_RESPONSE_HTML, endpoint='teams/LAL')
    df = response.process_data(table='LAL')
    assert list(df.columns) == INDEX_COLUMNS
    assert len(df) == 1
    assert df.iloc[0]['Season'] == '2022-23'

  def test_skips_thead_rows(self):
    response = IndexResponse(content=INDEX_RESPONSE_HTML, endpoint='teams/LAL')
    df = response.process_data(table='LAL')
    # The thead row above would have produced None for every column had it
    # not been excluded.
    assert df['Season'].notna().all()


# ---------------------------------------------------------------------------
# Endpoint validation (runs in __init__ before any request)
# ---------------------------------------------------------------------------
def test_index_rejects_member_of_unrelated_enum():
  # `Leagues.NBA` is an Enum but not a `Team` member, so the validator
  # raises before any network call. Passing a raw string would explode
  # with TypeError on Python 3.10 instead (latent bug in the library).
  with pytest.raises(InvalidTeamAbbreviation, match='abbreviation NBA is invalid'):
    Index(Leagues.NATIONAL_BASKETBALL_ASSOCIATION, load=False, save=False)
