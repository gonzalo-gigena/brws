"""Smoke tests for the error classes' message formatting.

The brws codebase asserts on these messages in user-facing code paths,
so a typo here would be a real regression.
"""
import pytest

from brws.library.errors import (
  EmptyContent,
  InvalidGameReference,
  InvalidLeague,
  InvalidLocation,
  InvalidMonth,
  InvalidPeriodType,
  InvalidPlayerAndSeason,
  InvalidSeason,
  InvalidTableName,
  InvalidTeamAbbreviation,
  InvalidType,
  TableHasNoPeriodOrLocation,
)


@pytest.mark.parametrize(
    ('exc_factory', 'expected'),
    [
        (lambda: InvalidSeason(2030), 'Season end year of 2030 is invalid'),
        (lambda: InvalidGameReference('abc'), 'Game reference abc is invalid'),
        (lambda: InvalidTeamAbbreviation('XYZ'), 'Team with abbreviation XYZ is invalid'),
        (lambda: InvalidTableName('bad'), 'Table name bad is invalid'),
        (lambda: InvalidPeriodType('q9'), 'Period type q9 is invalid'),
        (lambda: InvalidType('foo', 'bar'), 'Table bar has no type foo'),
        (lambda: InvalidLeague('NHL'), 'League NHL is invalid'),
        (lambda: InvalidLocation('moon'), 'Location moon is invalid'),
        (lambda: TableHasNoPeriodOrLocation('xyz'),
         'Table name xyz has no period type or location'),
        (lambda: InvalidPlayerAndSeason('jamesle01', 1950),
         "Player with identifier 'jamesle01' in season ending in 1950 is invalid"),
        (lambda: InvalidMonth(13), 'Month 13 is invalid'),
        (lambda: EmptyContent(True, 'http://x'), 'No content to load for http://x'),
        (lambda: EmptyContent(False, 'http://x'), 'No content to save for http://x'),
    ],
)
def test_error_message_format(exc_factory, expected):
  exc = exc_factory()
  assert isinstance(exc, Exception)
  assert str(exc) == expected


def test_empty_content_load_vs_save_differs_by_verb():
  load_msg = str(EmptyContent(True, 'http://x'))
  save_msg = str(EmptyContent(False, 'http://x'))
  assert 'load' in load_msg and 'save' in save_msg
  assert load_msg != save_msg


def test_errors_are_raisable_and_catchable():
  with pytest.raises(InvalidTableName) as exc_info:
    raise InvalidTableName('foo')
  assert str(exc_info.value) == 'Table name foo is invalid'
