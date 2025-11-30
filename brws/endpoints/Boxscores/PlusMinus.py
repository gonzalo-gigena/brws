from brws.endpoints.types_ import GameReference
from brws.library.endpoint import Endpoint
from brws.library.rawHtmlResponse import RawHtmlResponse


class PlusMinusResponse(RawHtmlResponse):
  # TODO
  def process_data(self, **kwargs):
    data = {}
    try:
      query = ''
      table_element = self._find_elements(query)
      data = table_element
    except AttributeError as e:
      print(e)
    return data


class PlusMinus(Endpoint):
  def __init__(self, game_reference: GameReference, **kwargs):
    super().__init__(
        f'boxscores/pbp/{game_reference}.html',
        kwargs.get('output', self._calling_directory()),
        response=PlusMinusResponse,
    )

    self.get_request(**kwargs)
