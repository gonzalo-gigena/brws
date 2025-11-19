from brws.library.endpoint import Endpoint


# TODO
class Index(Endpoint):
  def __init__(self, **kwargs):
    super().__init__(
        'coaches', kwargs.get('output', self._calling_directory()), table='coaches'
    )

    self.get_request(**kwargs)
