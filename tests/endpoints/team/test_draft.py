"""Tests for `brws.endpoints.Team.Draft`.

The endpoint references `self._find_element(...)`, which doesn't exist on
`RawHtmlResponse` (only the plural `_find_elements` is defined). This
file pins the bug so adding the method later flips the test red.
"""
from brws.endpoints.Team.Draft import DraftResponse


def test_draft_uses_undefined_find_element_method():
  assert not hasattr(DraftResponse, '_find_element')
