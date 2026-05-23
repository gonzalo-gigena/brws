"""Tests for `brws.endpoints.Team.People`.

`PeopleResponse.process_data` calls `self._load_table(...)`, which
doesn't exist on `RawHtmlResponse`. This file pins the bug so adding the
method later flips the test red.
"""
from brws.endpoints.Team.People import PeopleResponse


def test_people_uses_undefined_load_table_method():
  assert not hasattr(PeopleResponse, '_load_table')
