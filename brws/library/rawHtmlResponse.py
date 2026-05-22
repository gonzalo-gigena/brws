from typing import Optional, Type
from abc import ABC, abstractmethod
from typing import Any, Iterable, List, Optional

import lxml.html
import pandas as pd

from brws.endpoints.types_ import Table
from brws.library.Row import Row


from brws.library.errors import InvalidTableName


class RawHtmlResponse(ABC):
  def __init__(self, content: str, endpoint: str) -> None:
    if not content:
      raise ValueError(f'Empty content for endpoint {endpoint!r}')
    self._content = content
    self._endpoint = endpoint
    self._html = lxml.html.fromstring(self._content)

  def _find_elements(self, query: str) -> List[Any]:
    return self._html.xpath(query)

  def _find_table(self, table_id: str) -> Any:
    elements = self._find_elements(self._table_query(table_id))
    if not elements:
      raise InvalidTableName(table_id)
    return elements[0]

  def _table_query(self, table_id: str) -> str:
    return f"//table[@id='{table_id}']"

  def _exclude_rows_query(self, exclude: Optional[Iterable[str]] = None) -> str:
    exclude_classes = exclude or ['thead']
    return (
        './/tbody/tr[not('
        + ' or '.join(f"contains(@class, '{c}')" for c in exclude_classes)
        + ')]'
    )

  def _rows_query(self) -> str:
    return './/tbody//tr'

  @abstractmethod
  def process_data(self, **kwargs: Any) -> Any:
    ...


class RawHtmlResponseSingleTable(RawHtmlResponse):
  """
  Subclass needs to define rowClass as a Row class in order to function
  """
  rowClass: Optional[Type[Row]] = None

  def process_data(self, **kwargs: Any) -> pd.DataFrame:
    rows = []
    table_id = kwargs['table']

    table_element = self._find_table(table_id)
    trs = table_element.xpath(self._exclude_rows_query())
    for tr in trs:
      rows.append(self.rowClass(tr).to_dict())

    return pd.DataFrame(data=rows)


class RawHtmlResponseMultiTable(RawHtmlResponse):
  """
  Subclass needs to define rowClasses as a dictionary of Table values to Row classes in order to function
  """
  rowClasses: dict[Table, Type[Row]] = {}

  def process_data(self, **kwargs: Any) -> dict:
    data = {}
    tables = kwargs['tables']

    for table_id in tables:
      rows = []
      table_element = self._find_table(table_id)

      trs = table_element.xpath(self._rows_query())
      row = self.rowClasses.get(table_id)
      for tr in trs:
        rows.append(row(tr).to_dict())

      data[table_id] = pd.DataFrame(data=rows)

    return data
