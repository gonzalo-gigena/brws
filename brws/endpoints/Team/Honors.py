import pandas as pd

from brws.endpoints.Team.Rows import HonorsRow
from brws.endpoints.Team.Tables import HonorsTable
from brws.library.endpoint import Endpoint
from brws.library.response import Responsev2

# TODO:There is an issue with enums having multiple same values 
HONORS_TABLE_ID_TO_URL = {
    HonorsTable.ALL_STAR: 'all_star',
    HonorsTable.HALL_OF_FAME: 'hof'
}

class HonorsResponse(Responsev2):
    def process_data(self, **kwargs):
        rows = []
        table_id = kwargs['table']

        div_element = self._find_elements(f"//div[@id='{table_id}']")[0]
        table_elements = div_element.xpath(".//table[@class='no_columns']")
        for table_element in table_elements:
            rows.append(HonorsRow(table_element).to_dict())

        return pd.DataFrame(data=rows)


class Honors(Endpoint):
    def __init__(self, team, table_id, **kwargs):
        self._check_team(team)
        self._check_table(table_id, HonorsTable)

        table_url = HONORS_TABLE_ID_TO_URL[table_id]
        super().__init__(
            f'teams/{team}/{table_url}.html',
            kwargs.get('output', self._calling_directory()),
            response = HonorsResponse,
            table = table_id,
        )
        self.get_request(**kwargs)
