"""Tests for `brws.endpoints.Team.H2H`.

The module references `H2HRow`, which isn't defined anywhere yet. Just
importing it must raise `NameError`; this file pins that.
"""
import pytest


def test_h2h_module_imports_undefined_row_class():
  with pytest.raises(NameError, match='H2HRow'):
    __import__('brws.endpoints.Team.H2H', fromlist=['H2H'])
