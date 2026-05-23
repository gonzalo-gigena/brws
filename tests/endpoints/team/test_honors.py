"""Offline tests for `brws.endpoints.Team.Honors`.

Drives the production `HonorsRow` and `HonorsResponse` with hand-rolled
HTML fragments so the suite stays fully offline.
"""
import lxml.html
import pytest

from brws.endpoints.Team.Honors import Honors, HonorsResponse
from brws.endpoints.Team.Rows import HonorsRow
from brws.endpoints.Team.Tables import HonorsTable, StatsTables
from brws.endpoints.types_ import Leagues, Team
from brws.library.errors import InvalidTableName, InvalidTeamAbbreviation


def _row_columns(row_cls):
  """Return just the column names declared by a `Row` subclass."""
  return [name for name, *_ in row_cls(html=None).columns]


HONORS_COLUMNS = _row_columns(HonorsRow)


# ---------------------------------------------------------------------------
# Schema sanity
# ---------------------------------------------------------------------------
def test_honors_row_columns_match_documented_layout():
  assert HONORS_COLUMNS == ['Type', 'Player Name', 'Player Reference']


# ---------------------------------------------------------------------------
# HonorsRow
# ---------------------------------------------------------------------------
HONORS_TABLE_HTML = """
<table class='no_columns'>
  <caption class='poptip'>All-Star Selections</caption>
  <tbody>
    <tr><td><a href='/players/j/jamesle01.html'>LeBron James</a></td></tr>
    <tr><td><a href='/players/d/davisan02.html'>Anthony Davis</a></td></tr>
  </tbody>
</table>
"""


class TestHonorsRow:
  def test_extracts_type_and_aggregated_players(self):
    table_elem = lxml.html.fragment_fromstring(HONORS_TABLE_HTML)
    row = HonorsRow(table_elem).to_dict()
    assert row['Type'] == 'All-Star Selections'
    assert row['Player Name'] == 'LeBron James,Anthony Davis'
    assert row['Player Reference'] == 'jamesle01,davisan02'

  def test_single_player_currently_returns_empty_string(self):
    # Latent bug: `Row._apply_func` passes a single `<a>` element directly
    # to `extract_players_name`, but that helper iterates over the input
    # as if it were a list. When iterated, the `<a>` yields its child
    # text nodes (none here), so the join produces an empty string. This
    # test pins the current (buggy) behaviour; flip it to the expected
    # name once `_apply_func` is updated to normalise single matches into
    # a list.
    single_player_html = """
    <table class='no_columns'>
      <caption class='poptip'>Hall of Fame</caption>
      <tbody>
        <tr><td><a href='/players/j/jabbka01.html'>Kareem Abdul-Jabbar</a></td></tr>
      </tbody>
    </table>
    """
    row = HonorsRow(lxml.html.fragment_fromstring(single_player_html)).to_dict()
    assert row['Type'] == 'Hall of Fame'
    assert row['Player Name'] == ''
    assert row['Player Reference'] == ''


# ---------------------------------------------------------------------------
# HonorsResponse
# ---------------------------------------------------------------------------
HONORS_RESPONSE_HTML = f"""
<html><body>
<div id='div_leaderboard'>
  {HONORS_TABLE_HTML}
</div>
</body></html>
"""


class TestHonorsResponse:
  def test_returns_dataframe_with_expected_schema(self):
    response = HonorsResponse(content=HONORS_RESPONSE_HTML, endpoint='teams/LAL/all_star.html')
    df = response.process_data(table=HonorsTable.ALL_STAR)
    assert list(df.columns) == HONORS_COLUMNS
    assert len(df) == 1
    assert df.iloc[0]['Type'] == 'All-Star Selections'


# ---------------------------------------------------------------------------
# Endpoint validation (runs in __init__ before any request)
# ---------------------------------------------------------------------------
def test_honors_rejects_member_of_unrelated_enum():
  # `Leagues.NBA` is an Enum but not a `Team` member, so the validator
  # raises before any network call.
  with pytest.raises(InvalidTeamAbbreviation, match='abbreviation NBA is invalid'):
    Honors(
        Leagues.NATIONAL_BASKETBALL_ASSOCIATION,
        HonorsTable.ALL_STAR,
        load=False, save=False,
    )


class TestHonorsTableValidation:
  def test_rejects_table_id_from_unrelated_enum(self):
    with pytest.raises(InvalidTableName):
      Honors(
          Team.LOS_ANGELES_LAKERS, StatsTables.ROSTER, load=False, save=False,
      )
