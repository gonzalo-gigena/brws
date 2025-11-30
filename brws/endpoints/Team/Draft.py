from brws.endpoints.Team.Tables import TeamTables
from brws.endpoints.types_ import Team
from brws.library.constants import REMOVE_DEFAULT
from brws.library.endpoint import Endpoint
from brws.library.rawHtmlResponse import RawHtmlResponse
from brws.library.to_dataframe import convert_to_df
from brws.library.utils import get_reference

# TODO update to match the other endppints


class DraftResponse(RawHtmlResponse):
  def process_data(self, **kwargs):
    table_id = kwargs['table']
    extract_links = kwargs['extract_links']
    table_element = self._find_element('table', {'id': table_id})

    df = convert_to_df(
        table_element, extract_links=extract_links, remove_headers=REMOVE_DEFAULT
    )

    for column in df.columns:
      if column == 'Player':
        df['Player Reference'] = df['Player'].apply(
            lambda x: get_reference(x[1], 'player')
        )
      df[column] = df[column].apply(lambda x: x[0])

    return df


class Draft(Endpoint):
  def __init__(self, team: Team, **kwargs):
    self._check_team(team)

    super().__init__(
        f'teams/{team}/draft.html',
        kwargs.get('output', self._calling_directory()),
        response=DraftResponse,
        table=TeamTables.Draft,
        extract_links='body',
    )
    self.get_request(**kwargs)
