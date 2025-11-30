from typing import Optional, Type

import lxml.html
import pandas as pd

from brws.endpoints.types_ import Table
from brws.library.Row import Row


class RawHtmlResponse:
  def __init__(self, content, endpoint):
    self._content = content
    self._endpoint = endpoint
    # TODO if the payload is not processed it throws an error
    self._html = lxml.html.fromstring(self._content)

  def _find_elements(self, query):
    element = self._html.xpath(query)
    return element

  def _to_string(self, elem):
    return lxml.html.tostring(elem).decode()

  def _table_query(self, table_id):
    return f"//table[@id='{table_id}']"

  def _exclude_rows_query(self, exclude=None):
    exclude_classes = exclude or ['thead']
    return (
        './/tbody/tr[not('
        + ' or '.join(f"contains(@class, '{c}')" for c in exclude_classes)
        + ')]'
    )

  def _rows_query(self):
    return './/tbody//tr'

  def process_data(self, **kwargs):
    raise NotImplementedError(
        'process_data method must be implemented in the subclass'
    )


class RawHtmlResponseSingleTable(RawHtmlResponse):
  """
  Subclass needs to define rowClass as a Row class in order to function
  """
  rowClass: Optional[Type[Row]] = None

  def process_data(self, **kwargs):
    rows = []
    table_id = kwargs['table']

    table_element = self._find_elements(self._table_query(table_id))[0]
    trs = table_element.xpath(self._exclude_rows_query())
    for tr in trs:
      rows.append(self.rowClass(tr).to_dict())

    return pd.DataFrame(data=rows)


class RawHtmlResponseMultiTable(RawHtmlResponse):
  """
  Subclass needs to define rowClasses as a dictionary of Table values to Row classes in order to function
  """
  rowClasses: dict[Table, Type[Row]] = {}

  def process_data(self, **kwargs):
    print('hola')
    data = {}
    tables = kwargs['tables']

    for table_id in tables:
      rows = []
      table_element = self._find_elements(self._table_query(table_id))[0]

      trs = table_element.xpath(self._rows_query())
      row = self.rowClasses.get(table_id)
      for tr in trs:
        rows.append(row(tr).to_dict())

      data[table_id] = pd.DataFrame(data=rows)

    return data
