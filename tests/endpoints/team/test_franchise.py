"""Offline tests for `brws.endpoints.Team.Franchise`.

Drives the production `FranchiseRow` and `FranchiseResponse` with a
hand-rolled HTML fragment so the suite stays fully offline.
"""
import lxml.html

from brws.endpoints.Team.Franchise import FranchiseResponse
from brws.endpoints.Team.Rows import FranchiseRow
from brws.endpoints.Team.Tables import TeamFranchisesTables


def _row_columns(row_cls):
  """Return just the column names declared by a `Row` subclass."""
  return [name for name, *_ in row_cls(html=None).columns]


def _tr(html: str):
  """Parse an HTML snippet into the row element used by `Row`."""
  return lxml.html.fragment_fromstring(html)


FRANCHISE_COLUMNS = _row_columns(FranchiseRow)


# ---------------------------------------------------------------------------
# Schema sanity
# ---------------------------------------------------------------------------
def test_franchise_row_columns_match_documented_layout():
  assert FRANCHISE_COLUMNS == [
      'Franchise', 'League', 'From', 'To', 'Years',
      'G', 'W', 'L', 'W/L%',
      'Playoffs', 'Div', 'Conf', 'Champ',
  ]


# ---------------------------------------------------------------------------
# FranchiseRow
# ---------------------------------------------------------------------------
FRANCHISE_ROW_HTML = """
<tr>
  <th data-stat='franch_name'>Los Angeles Lakers</th>
  <td data-stat='lg_id'>NBA</td>
  <td data-stat='year_min'>1949</td>
  <td data-stat='year_max'>2024</td>
  <td data-stat='years'>76</td>
  <td data-stat='g'>5979</td>
  <td data-stat='wins'>3520</td>
  <td data-stat='losses'>2459</td>
  <td data-stat='win_loss_pct'>.589</td>
  <td data-stat='years_playoffs'>63</td>
  <td data-stat='years_division_champion'>33</td>
  <td data-stat='years_conference_champion'>32</td>
  <td data-stat='years_league_champion'>17</td>
</tr>
"""


class TestFranchiseRow:
  def test_extracts_franchise_fields(self):
    row = FranchiseRow(_tr(FRANCHISE_ROW_HTML)).to_dict(active=True)
    assert row['Franchise'] == 'Los Angeles Lakers'
    assert row['League'] == 'NBA'
    assert row['From'] == '1949'
    assert row['To'] == '2024'
    assert row['Years'] == '76'
    assert row['Champ'] == '17'

  def test_active_flag_is_propagated(self):
    assert FranchiseRow(_tr(FRANCHISE_ROW_HTML)).to_dict(active=True)['Active'] is True
    assert FranchiseRow(_tr(FRANCHISE_ROW_HTML)).to_dict(active=False)['Active'] is False

  def test_team_name_data_stat_is_also_accepted(self):
    # The Row's XPath accepts either `franch_name` *or* `team_name` so it
    # can ingest both the active and defunct franchises tables.
    html = FRANCHISE_ROW_HTML.replace(
        "data-stat='franch_name'", "data-stat='team_name'"
    )
    assert FranchiseRow(_tr(html)).to_dict(active=False)['Franchise'] == 'Los Angeles Lakers'


# ---------------------------------------------------------------------------
# FranchiseResponse
# ---------------------------------------------------------------------------
FRANCHISE_RESPONSE_HTML = f"""
<html><body>
<table id='teams_active'>
  <tbody>
    <tr class='thead'><th>header</th></tr>
    {FRANCHISE_ROW_HTML}
  </tbody>
</table>
<table id='teams_defunct'>
  <tbody>
    <tr class='thead'><th>header</th></tr>
    {FRANCHISE_ROW_HTML.replace('Los Angeles Lakers', 'Seattle SuperSonics')
                       .replace("data-stat='franch_name'", "data-stat='team_name'")}
  </tbody>
</table>
</body></html>
"""


class TestFranchiseResponse:
  def test_concatenates_active_and_defunct_rows(self):
    response = FranchiseResponse(
        content=FRANCHISE_RESPONSE_HTML, endpoint='teams'
    )
    df = response.process_data(tables=TeamFranchisesTables)
    assert len(df) == 2
    assert set(df['Active']) == {True, False}

  def test_active_table_rows_carry_active_true(self):
    response = FranchiseResponse(
        content=FRANCHISE_RESPONSE_HTML, endpoint='teams'
    )
    df = response.process_data(tables=TeamFranchisesTables)
    active_row = df[df['Franchise'] == 'Los Angeles Lakers'].iloc[0]
    defunct_row = df[df['Franchise'] == 'Seattle SuperSonics'].iloc[0]
    # `bool(active_row['Active'])` is the safe comparison: pandas wraps
    # the underlying value as `numpy.bool_`, which is not `True`.
    assert bool(active_row['Active']) is True
    assert bool(defunct_row['Active']) is False
