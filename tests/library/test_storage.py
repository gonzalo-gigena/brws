import os

import pytest

from brws.library.errors import EmptyContent
from brws.library.storage import Storage


URL = 'http://example.com/x'


@pytest.fixture
def storage_factory(tmp_path):
  """Build a `Storage` rooted at a fresh temporary directory."""

  def make(endpoint: str = 'leagues/nba_2023_leaders.html') -> Storage:
    return Storage(endpoint, str(tmp_path))

  return make


def test_get_returns_none_when_file_missing(storage_factory):
  assert storage_factory().get(URL) is None


def test_save_then_get_round_trips_content(storage_factory):
  storage = storage_factory()
  storage.save('hello world', URL)
  assert storage.get(URL) == 'hello world'


def test_save_creates_storage_directory(tmp_path, storage_factory):
  storage = storage_factory('subdir/nested.html')
  assert not (tmp_path / 'storage').exists()
  storage.save('content', URL)
  assert (tmp_path / 'storage').is_dir()


def test_endpoint_path_separators_become_file_name_hyphens(tmp_path, storage_factory):
  storage_factory('boxscores/202402030ATL.html').save('x', URL)
  expected = tmp_path / 'storage' / 'boxscores-202402030ATL.html.txt'
  assert expected.is_file()


def test_save_rejects_empty_content(storage_factory):
  storage = storage_factory()
  with pytest.raises(EmptyContent, match=f'No content to save for {URL}'):
    storage.save('', URL)


def test_save_rejects_none_content(storage_factory):
  storage = storage_factory()
  with pytest.raises(EmptyContent, match=f'No content to save for {URL}'):
    storage.save(None, URL)


def test_get_raises_on_existing_but_empty_file(tmp_path, storage_factory):
  storage = storage_factory('a.html')
  # Touch the on-disk file directly to simulate a corrupted cache.
  (tmp_path / 'storage').mkdir()
  (tmp_path / 'storage' / 'a.html.txt').touch()
  with pytest.raises(EmptyContent, match=f'No content to load for {URL}'):
    storage.get(URL)


def test_save_overwrites_existing_file(storage_factory):
  storage = storage_factory()
  storage.save('first', URL)
  storage.save('second', URL)
  assert storage.get(URL) == 'second'


def test_unicode_round_trips(storage_factory):
  storage = storage_factory()
  payload = 'players: Nikola Jokić, Luka Dončić, Bogdan Bogdanović'
  storage.save(payload, URL)
  assert storage.get(URL) == payload


def test_different_endpoints_use_distinct_files(tmp_path):
  a = Storage('leagues/nba_2023_leaders.html', str(tmp_path))
  b = Storage('leagues/nba_2024_leaders.html', str(tmp_path))
  a.save('alpha', URL)
  b.save('beta', URL)
  assert a.get(URL) == 'alpha'
  assert b.get(URL) == 'beta'
  assert len(list((tmp_path / 'storage').iterdir())) == 2
