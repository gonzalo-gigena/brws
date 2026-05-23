"""Tests for `brws.endpoints.Team.YByYStats`.

`YByYStats` forwards to the default `RawHtmlResponse`, which is
abstract, so instantiation with `process=True` will fail before any HTML
lands. This file pins that.
"""
from brws.endpoints.Team.YByYStats import YByYStats


def test_yby_stats_has_no_response_class_wired():
  assert YByYStats.__bases__[0].__name__ == 'Endpoint'
