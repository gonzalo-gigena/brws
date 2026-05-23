"""Tests for `brws.endpoints.Team.Leaders`.

`LeadersTable.SEASON_LEADERS` and `LeadersTable.CAREER_LEADERS` collide
on the real value 'div_leaders'; this file pins the resulting (buggy)
CustomEnum behaviour so adding a fix later flips the test red.
"""
from brws.endpoints.Team.Tables import LeadersTable


def test_leaders_table_value_is_a_tuple_due_to_customenum_collision():
  # `CustomEnum` makes the two members distinct by embedding the
  # declaration order: `LeadersTable.SEASON_LEADERS.value` is therefore
  # `('div_leaders', 0)`. The endpoint passes `.value` straight through to
  # the xpath query, which currently breaks lookups.
  assert LeadersTable.SEASON_LEADERS.value == ('div_leaders', 0)
  assert LeadersTable.CAREER_LEADERS.value == ('div_leaders', 1)
