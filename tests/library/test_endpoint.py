"""Offline tests for `brws.library.endpoint.Endpoint`.

`Endpoint` is a thin layer over `HTTP` that exposes:

* a family of `_check_*` validators reused by every endpoint subclass
* the public `get_tables` / `get_table` accessors
* `_calling_directory`, which decides where each endpoint persists fixtures

These tests instantiate `Endpoint` directly (a no-op since the base
constructor merely stores attributes) and seed `_data` to mimic a
processed response.
"""
import os

import pytest

from brws.endpoints.types_ import Leagues, Team
from brws.library.endpoint import Endpoint
from brws.library.errors import (
  InvalidLeague,
  InvalidTableName,
  InvalidTeamAbbreviation,
  InvalidType,
)
from brws.library.rawHtmlResponse import RawHtmlResponse


class _Noop(RawHtmlResponse):
  """Bypasses lxml parsing so we never need real HTML in these tests."""

  def __init__(self, content, endpoint):
    self._content = content
    self._endpoint = endpoint

  def process_data(self, **kwargs):
    return None


@pytest.fixture
def endpoint(tmp_path):
  """A bare `Endpoint` rooted at `tmp_path`, with no network/parsing wiring."""
  return Endpoint('test/endpoint.html', str(tmp_path), response=_Noop)


# ---------------------------------------------------------------------------
# _check_date
# ---------------------------------------------------------------------------
class TestCheckDate:
  @pytest.mark.parametrize(
      ('day', 'month', 'year'),
      [(1, 1, 2024), (29, 2, 2024), (31, 12, 1946), (15, 6, 1999)],
  )
  def test_accepts_valid_calendar_dates(self, endpoint, day, month, year):
    endpoint._check_date(day, month, year)

  def test_rejects_invalid_month(self, endpoint):
    with pytest.raises(ValueError, match=r'month must be in 1\.\.12'):
      endpoint._check_date(1, 20, 2024)

  def test_rejects_february_30(self, endpoint):
    with pytest.raises(ValueError):
      endpoint._check_date(30, 2, 2024)

  def test_rejects_february_29_on_non_leap_year(self, endpoint):
    with pytest.raises(ValueError):
      endpoint._check_date(29, 2, 2023)


# ---------------------------------------------------------------------------
# _check_league
# ---------------------------------------------------------------------------
class TestCheckLeague:
  def test_accepts_nba_for_modern_year(self, endpoint):
    endpoint._check_league(Leagues.NATIONAL_BASKETBALL_ASSOCIATION, 2023)

  def test_accepts_baa_for_1947(self, endpoint):
    endpoint._check_league(Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA, 1947)

  def test_accepts_aba_for_1972(self, endpoint):
    endpoint._check_league(Leagues.AMERICAN_BASKETBALL_ASSOCIATION, 1972)

  def test_rejects_baa_outside_window(self, endpoint):
    with pytest.raises(InvalidLeague, match='League BAA is invalid'):
      endpoint._check_league(Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA, 2023)

  def test_rejects_aba_outside_window(self, endpoint):
    with pytest.raises(InvalidLeague, match='League ABA is invalid'):
      endpoint._check_league(Leagues.AMERICAN_BASKETBALL_ASSOCIATION, 2023)

  def test_baa_outside_window_message_uses_real_value(self, endpoint):
    # The exception message renders the enum member's `real_value`, so this
    # pins both the raise path and the `__str__` of `CustomEnum`.
    with pytest.raises(InvalidLeague) as exc_info:
      endpoint._check_league(Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA, 2023)
    assert str(exc_info.value) == 'League BAA is invalid'


# ---------------------------------------------------------------------------
# _check_team
# ---------------------------------------------------------------------------
class TestCheckTeam:
  @pytest.mark.parametrize(
      'team',
      [Team.LOS_ANGELES_LAKERS, Team.MIAMI_HEAT, Team.SEATTLE_SUPERSONICS],
  )
  def test_accepts_known_team_members(self, endpoint, team):
    endpoint._check_team(team)

  def test_rejects_member_of_unrelated_enum(self, endpoint):
    # `Leagues.NBA` is an Enum but not a `Team`, so the membership check
    # returns False rather than raising the bare TypeError that a raw str
    # would trigger from Python 3.10's `EnumMeta.__contains__`.
    with pytest.raises(InvalidTeamAbbreviation, match='abbreviation NBA is invalid'):
      endpoint._check_team(Leagues.NATIONAL_BASKETBALL_ASSOCIATION)


# ---------------------------------------------------------------------------
# _check_table / _check_tables / _check_type
# ---------------------------------------------------------------------------
from brws.endpoints.types_ import Table  # noqa: E402  (kept near usage for clarity)


class _SampleTables(Table):
  ALPHA = 'a'
  BETA = 'b'


class _OtherTables(Table):
  """Disjoint enum used to drive "wrong-type member" rejection paths."""
  OMEGA = 'o'


class TestCheckTable:
  def test_accepts_known_member(self, endpoint):
    endpoint._check_table(_SampleTables.ALPHA, _SampleTables)

  def test_rejects_member_of_unrelated_enum(self, endpoint):
    # CustomEnum.__str__ returns the `real_value`, so the message uses 'o'.
    with pytest.raises(InvalidTableName, match='Table name o is invalid'):
      endpoint._check_table(_OtherTables.OMEGA, _SampleTables)


class TestCheckTables:
  def test_none_is_allowed(self, endpoint):
    endpoint._check_tables(None, _SampleTables)

  def test_empty_iterable_is_allowed(self, endpoint):
    endpoint._check_tables([], _SampleTables)

  def test_accepts_subset_of_enum(self, endpoint):
    endpoint._check_tables([_SampleTables.ALPHA], _SampleTables)

  def test_rejects_first_unknown_member(self, endpoint):
    with pytest.raises(InvalidTableName, match='Table name o is invalid'):
      endpoint._check_tables(
          [_SampleTables.ALPHA, _OtherTables.OMEGA], _SampleTables
      )


class TestCheckType:
  def test_accepts_known_type(self, endpoint):
    endpoint._check_type(_SampleTables.ALPHA, 'sometable', _SampleTables)

  def test_rejects_member_of_unrelated_enum(self, endpoint):
    with pytest.raises(InvalidType, match='Table sometable has no type o'):
      endpoint._check_type(_OtherTables.OMEGA, 'sometable', _SampleTables)


# ---------------------------------------------------------------------------
# get_tables / get_table
# ---------------------------------------------------------------------------
class TestGetTables:
  def test_returns_empty_when_data_is_none(self, endpoint):
    assert list(endpoint.get_tables()) == []

  def test_returns_data_keys_when_populated(self, endpoint):
    endpoint._data = {'basic': 'df1', 'advanced': 'df2'}
    assert sorted(endpoint.get_tables()) == ['advanced', 'basic']


class TestGetTable:
  def test_no_argument_returns_full_data_dict(self, endpoint):
    payload = {'basic': 'df1', 'advanced': 'df2'}
    endpoint._data = payload
    assert endpoint.get_table() is payload

  def test_named_table_returns_matching_value(self, endpoint):
    endpoint._data = {'basic': 'df1', 'advanced': 'df2'}
    assert endpoint.get_table('basic') == 'df1'

  def test_unknown_table_name_raises(self, endpoint):
    endpoint._data = {'basic': 'df1'}
    with pytest.raises(InvalidTableName, match='Table name missing is invalid'):
      endpoint.get_table('missing')

  def test_none_data_returns_falsy(self, endpoint):
    # With `_data = None`, calling `get_table()` (no name) hits the early
    # `if not table_name` branch and returns None as-is.
    assert endpoint.get_table() is None


# ---------------------------------------------------------------------------
# _calling_directory
# ---------------------------------------------------------------------------
class TestCallingDirectory:
  def test_returns_caller_directory(self, endpoint):
    # Wrapping the protected method one frame deep mimics how subclasses use
    # it from their own `__init__` (stack depth 2 from `_calling_directory`).
    def caller():
      return endpoint._calling_directory()

    assert caller() == os.path.dirname(os.path.abspath(__file__))
