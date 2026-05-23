"""Tests for `brws.endpoints.Coach.Index`."""
from brws.endpoints.Coach.Index import Index


def test_coach_index():
  index = Index(load=True)
  df = index.get_table()

  assert len(df) > 0

  first_row = df.iloc[0]
  assert len(first_row) > 0
