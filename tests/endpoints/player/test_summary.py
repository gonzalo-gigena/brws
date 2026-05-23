"""Tests for `brws.endpoints.Player.Summary`.

The Player module has no offline fixtures yet, so the error tests
intentionally hit basketball-reference.com. They assert structural error
properties (URL + HTTP error category) rather than exact strings so they
remain resilient to incidental status codes such as 429 (rate-limited).
"""
import pytest
import requests

from brws.endpoints.Player.Summary import Summary
from brws.endpoints.Player.Tables import PlayersTable
from brws.endpoints.types_ import PlayerReference

BASE_URL = 'https://www.basketball-reference.com'


# ---------------------------------------------------------------------------
# Happy paths
# ---------------------------------------------------------------------------
def test_player_summary():
  # Using a known player reference
  player_reference: PlayerReference = 'jamesle01'
  summary = Summary(player_reference, load=True)

  tables = summary.get_tables()
  assert len(tables) > 0

  # Check that we can get at least one table
  for table in tables:
    df = summary.get_table(table)
    assert df is not None


def test_player_summary_with_tables():
  player_reference: PlayerReference = 'jamesle01'
  tables = [PlayersTable.PER_GAME]
  summary = Summary(player_reference, tables=tables, load=True)

  tables_result = summary.get_tables()
  assert len(tables_result) > 0


def test_player_summary_old():
  # Using an older player reference
  player_reference: PlayerReference = 'jordami01'
  summary = Summary(player_reference, load=True)

  tables = summary.get_tables()
  assert len(tables) > 0


# ---------------------------------------------------------------------------
# Error paths
# ---------------------------------------------------------------------------
def test_player_summary_invalid_reference_raises_http_error():
  player_reference: PlayerReference = 'invalid123'

  with pytest.raises(requests.exceptions.HTTPError) as exc_info:
    Summary(player_reference, load=False, process=True)

  response = exc_info.value.response
  assert player_reference in response.url
  assert 400 <= response.status_code < 500
