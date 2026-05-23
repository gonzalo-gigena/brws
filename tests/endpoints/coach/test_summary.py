"""Tests for `brws.endpoints.Coach.Summary`.

The Coach module has no offline fixtures yet, so the error tests
intentionally hit basketball-reference.com. They assert structural error
properties (URL + HTTP error category) rather than exact strings so they
remain resilient to incidental status codes such as 429 (rate-limited).
"""
import pytest
import requests

from brws.endpoints.Coach.Summary import Summary
from brws.endpoints.types_ import CoachReference

BASE_URL = 'https://www.basketball-reference.com'


# ---------------------------------------------------------------------------
# Happy paths
# ---------------------------------------------------------------------------
def test_coach_summary():
  # Using a known coach reference
  coach_reference: CoachReference = 'popovgr01c'
  summary = Summary(coach_reference, load=True)

  tables = summary.get_tables()
  assert len(tables) > 0

  # Check that we can get at least one table
  for table in tables:
    df = summary.get_table(table)
    assert df is not None


def test_coach_summary_old():
  # Using an older coach reference
  coach_reference: CoachReference = 'auerbre01c'
  summary = Summary(coach_reference, load=True)

  tables = summary.get_tables()
  assert len(tables) > 0


# ---------------------------------------------------------------------------
# Error paths
# ---------------------------------------------------------------------------
def test_coach_summary_invalid_reference_raises_http_error():
  coach_reference: CoachReference = 'invalid123'

  with pytest.raises(requests.exceptions.HTTPError) as exc_info:
    Summary(coach_reference, load=False, process=True)

  response = exc_info.value.response
  # The Coach Summary endpoint lives at /coaches/<initial>/<ref>.html;
  # we only need to confirm the request targeted the right resource.
  assert coach_reference in response.url
  assert 400 <= response.status_code < 500
