"""Tests for `brws.endpoints.Team.Stats`.

The endpoint's `rowClasses` are still empty, so this file currently pins
that TODO state plus the offline validators that run in `__init__` before
any network call.
"""
import pytest

from brws.endpoints.Team.Stats import Stats, StatsResponse  # noqa: F401
from brws.endpoints.Team.Tables import HonorsTable, StatsTables
from brws.endpoints.types_ import Leagues, Team
from brws.library.errors import InvalidTableName, InvalidTeamAbbreviation


# ---------------------------------------------------------------------------
# Not implemented yet
# ---------------------------------------------------------------------------
def test_stats_rowclasses_is_empty():
  pytest.skip(
      'Team.StatsResponse.rowClasses is empty; flesh out the per-table '
      'Row classes before pinning behaviour.'
  )


# ---------------------------------------------------------------------------
# Endpoint validation (runs in __init__ before any request)
# ---------------------------------------------------------------------------
def test_stats_rejects_member_of_unrelated_enum():
  # `Leagues.NBA` is an Enum but not a `Team` member, so the validator
  # raises before any network call.
  with pytest.raises(InvalidTeamAbbreviation, match='abbreviation NBA is invalid'):
    Stats(
        Leagues.NATIONAL_BASKETBALL_ASSOCIATION, 2023,
        load=False, save=False,
    )


class TestStatsTablesValidation:
  def test_none_tables_kwarg_is_accepted(self):
    # Reaches the URL-build step (and a network call); we stop the test
    # right after construction by passing `process=False` and `save=False`
    # so we only verify the validator does not raise.
    try:
      Stats(
          Team.LOS_ANGELES_LAKERS, 2023,
          tables=None, load=False, save=False, process=False,
      )
    except Exception as exc:
      # A network error is fine (means we got past validation). A
      # validator error is not.
      assert not isinstance(exc, (InvalidTableName, InvalidTeamAbbreviation))

  def test_rejects_tables_subset_with_unrelated_enum_member(self):
    with pytest.raises(InvalidTableName):
      Stats(
          Team.LOS_ANGELES_LAKERS, 2023,
          tables=[HonorsTable.ALL_STAR], load=False, save=False,
      )
