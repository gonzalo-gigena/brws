import pytest

from brws.endpoints.types_ import Leagues, Team
from brws.library.base_enum import CustomEnum


class SampleEnum(CustomEnum):
  ALPHA = 'A'
  BETA = 'B'
  GAMMA = 'G'


class TestCustomEnumValueUniqueness:
  def test_str_returns_real_value(self):
    assert str(SampleEnum.ALPHA) == 'A'
    assert str(SampleEnum.BETA) == 'B'

  def test_real_value_property(self):
    assert SampleEnum.ALPHA.real_value == 'A'

  def test_value_is_a_tuple_of_real_value_and_position(self):
    # Position guarantees uniqueness even when two members share a real value.
    assert SampleEnum.ALPHA.value == ('A', 0)
    assert SampleEnum.BETA.value == ('B', 1)
    assert SampleEnum.GAMMA.value == ('G', 2)

  def test_iteration_preserves_declaration_order(self):
    assert [m.real_value for m in SampleEnum] == ['A', 'B', 'G']


class TestCustomEnumWithDuplicates:
  """A plain Enum would alias members that share a value; CustomEnum should not."""

  def test_duplicate_real_values_yield_distinct_members(self):
    class Dup(CustomEnum):
      X1 = 'X'
      X2 = 'X'

    assert Dup.X1 is not Dup.X2
    assert Dup.X1.real_value == Dup.X2.real_value == 'X'
    assert Dup.X1.value != Dup.X2.value


# ---------------------------------------------------------------------------
# Concrete enums in brws.endpoints.types_
# ---------------------------------------------------------------------------
class TestLeagues:
  @pytest.mark.parametrize(
      ('member', 'expected'),
      [
          (Leagues.NATIONAL_BASKETBALL_ASSOCIATION, 'NBA'),
          (Leagues.AMERICAN_BASKETBALL_ASSOCIATION, 'ABA'),
          (Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA, 'BAA'),
      ],
  )
  def test_real_values(self, member, expected):
    assert member.real_value == expected
    assert str(member) == expected


class TestTeamEnum:
  def test_thirty_active_franchises(self):
    active = {
        Team.ATLANTA_HAWKS, Team.BOSTON_CELTICS, Team.BROOKLYN_NETS,
        Team.CHARLOTTE_HORNETS, Team.CHICAGO_BULLS, Team.CLEVELAND_CAVALIERS,
        Team.DALLAS_MAVERICKS, Team.DENVER_NUGGETS, Team.DETROIT_PISTONS,
        Team.GOLDEN_STATE_WARRIORS, Team.HOUSTON_ROCKETS, Team.INDIANA_PACERS,
        Team.LOS_ANGELES_CLIPPERS, Team.LOS_ANGELES_LAKERS,
        Team.MEMPHIS_GRIZZLIES, Team.MIAMI_HEAT, Team.MILWAUKEE_BUCKS,
        Team.MINNESOTA_TIMBERWOLVES, Team.NEW_ORLEANS_PELICANS,
        Team.NEW_YORK_KNICKS, Team.OKLAHOMA_CITY_THUNDER, Team.ORLANDO_MAGIC,
        Team.PHILADELPHIA_76ERS, Team.PHOENIX_SUNS,
        Team.PORTLAND_TRAIL_BLAZERS, Team.SACRAMENTO_KINGS,
        Team.SAN_ANTONIO_SPURS, Team.TORONTO_RAPTORS, Team.UTAH_JAZZ,
        Team.WASHINGTON_WIZARDS,
    }
    assert len(active) == 30

  def test_str_returns_abbreviation(self):
    assert str(Team.MIAMI_HEAT) == 'MIA'
    assert str(Team.SEATTLE_SUPERSONICS) == 'SEA'

  def test_real_values_are_unique(self):
    abbreviations = [t.real_value for t in Team]
    assert len(abbreviations) == len(set(abbreviations))
