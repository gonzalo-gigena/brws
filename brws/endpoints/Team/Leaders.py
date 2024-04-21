import pandas as pd

from brws.endpoints.Team.Tables import LeadersTable
from brws.library.Row import LeadersRow
from brws.library.endpoint import Endpoint
from brws.library.response import Responsev2

# TODO:There is an issue with enums having multiple same values 
LEADERS_TABLE_ID_TO_URL = {
    LeadersTable.SEASON_LEADERS: 'leaders_season',
    LeadersTable.CAREER_LEADERS: 'leaders_career',
}

class LeadersResponse(Responsev2):
    def process_data(self, **kwargs):
        table_id = kwargs['table']
        div_element = self._find_elements(f"//div[@id='{table_id}']")[0]
        table_elements = div_element.xpath(".//table[@class='columns']")

        rows = []
        for table_element in table_elements:
            rows.append(LeadersRow(table_element).to_dict())

        return pd.DataFrame(rows)

class Leaders(Endpoint):
    def __init__(self, team, table_id, **kwargs):
        print(table_id)
        self._check_team(team)
        self._check_table(table_id, LeadersTable)

        table_url = LEADERS_TABLE_ID_TO_URL[table_id]
        print(table_id.name, table_url, LEADERS_TABLE_ID_TO_URL[table_id])
        super().__init__(
            f'teams/{team}/{table_url}.html',
            kwargs.get('output', self._calling_directory()),
            response = LeadersResponse,
            table = table_id.value,
        )
        self.get_request(**kwargs)
