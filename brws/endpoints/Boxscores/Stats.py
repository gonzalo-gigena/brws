import pandas as pd

from brws.endpoints.Boxscores.Rows import AdvancedBoxScoreRow, BasicBoxScoreRow
from brws.library.endpoint import Endpoint
from brws.library.response import Responsev2
from brws.library.utils import data_from_table_name


"""
Depending on the season the game was played the amount of tables varies
for instance in the first nba season the four factors table does not exist
"""
class StatsResponse(Responsev2):
    @property
    def game_reference(self):
        return self._endpoint.split('.')[0].split('/')[-1]

    @property
    def scores(self):
        scorebox = self._find_elements("//div[@class='scorebox']")[0]
        matches = scorebox.xpath(".//*[re:match(text(), '^\d+-\d+$')]", namespaces={"re": "http://exslt.org/regular-expressions"})
        res = []
        for match in matches:
            res.appen(match.text_content())
        return res if len(res) else None

    @property
    def table_query(self):
        return "//table[contains(@id, 'box-')]"


    def process_data(self, **kwargs):
        data = {}
        basic_rows = []
        advanced_rows = []

        table_elements = self._find_elements(self.table_query)
        for table_element in table_elements:
            """
            Depending on the year the column name is either Starters or Player, if it Starters
            the first 5 players start the game the others are reserves, this happens for both
            basic and advanced tables
            """
            starter = len(table_element.xpath(".//tr[th[@aria-label='Starters']]")) == 1
            table_id = table_element.get('id')
            team, period, type_ = data_from_table_name(table_id)

            trs = table_element.xpath(self.exclude_rows_query())
            for i, tr in enumerate(trs):
                new_row = {
                    'Game Reference': self.game_reference,
                    'Team': team,
                    'Period': period,
                    'Starter': i < 5 if starter else None,
                }
                if type_ == 'basic':
                    new_row.update(BasicBoxScoreRow(tr).to_dict())
                    basic_rows.append(new_row)
                else:
                    new_row.update(AdvancedBoxScoreRow(tr).to_dict())
                    advanced_rows.append(new_row)

        data['basic'] = pd.DataFrame(data=basic_rows)
        data['advanced'] = pd.DataFrame(data=advanced_rows)
        if self.scores:
            data['scores'] = self.scores

        return data

class Stats(Endpoint):

    def __init__(self, game_reference, **kwargs):
        super().__init__(
            f'boxscores/{game_reference}.html',
            kwargs.get('output', self._calling_directory()),
            response = StatsResponse
        )

        self.get_request(**kwargs)
