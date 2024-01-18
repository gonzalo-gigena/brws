from bs4 import BeautifulSoup
import requests
from brs.endpoints.types_ import Leagues, Team

from brs.library.debug.debug import DEBUG
from brs.library.errors import InvalidLeague, InvalidTableName, InvalidTeamAbbreviation, InvalidType
from brs.library.to_dataframe import convert_to_df, remove_comments
from brs.library.utils import get_leagues


class Response:
    def __init__(self, content, url):
        self._content = content
        self._url = url

    def _find_elements(self, elem_type, attrs):
        soup = BeautifulSoup(self._content, 'html.parser')
        elem = soup.find_all(elem_type, attrs=attrs)
        return elem

    def _find_element(self, elem_type, attrs):
        soup = BeautifulSoup(self._content, 'html.parser')
        elem = soup.find(elem_type, attrs=attrs)
        return elem

    def load_table(self, table_id, extract_links=None):
        table = self._find_element('table', {'id': table_id})

        df_table = convert_to_df(table, extract_links)
        return df_table

    def load_tables(self, tables):
        data = {}
        for table_id in tables:
            try:
                df_table = self.load_table(table_id)
                data[table_id.name] = df_table
            except Exception as e:
                # Handle specific exceptions if needed
                print(f"Error loading table {table_id.name}: {e}")
        return data


class HTTP:
    __base_url = 'https://www.basketball-reference.com/{endpoint}'
    _data = {}
    _response = Response
    _endpoint = None
    _fetched = False
    
    def fetched(self):
        return self._fetched

    def _send_request(self):
        url = self.__base_url.format(endpoint=self._endpoint)

        debug = DEBUG(self._endpoint.lower(), url)
        content = debug.get_content()
        try:
            if not content:
                response = requests.get(url=url)
                url = response.url
                response.raise_for_status()
                self._fetched = True
                content = remove_comments(response.content)
                debug.save_content(content)
            
            #self._response = self._response(content=content, url=url)
            
        except requests.RequestException as e:
            # Handle request exceptions
            print(f"Request error: {e}")

class Endpoint(HTTP):
    _table = None
    _tables = []
    _extract_links = None

    def _check_league(league, year):
        if league not in Leagues or league not in get_leagues(year):
            raise InvalidLeague(league)

    def _check_table(table, tables):
        if table not in tables:
            raise InvalidTableName(table)
        
    def _check_tables(tables, enum):
        for table in tables:
            if table not in enum:
                raise InvalidTableName(table)
    
    def _check_team(team):
        if team not in Team:
            raise InvalidTeamAbbreviation(team)
    
    def _check_type(type_, table, tables):
        if type_ not in tables:
            raise InvalidType(type_, table)

    def get_tables(self):
        return self._data.keys()
    
    def get_table(self, table_name=None):
        if not table_name:
            return self._data
        if table_name not in self._data.keys():
            raise InvalidTableName(table_name)

        return self._data[table_name]
    
    def get_request(self):
        self._send_request()
        self._load_response()

    def _load_response(self):
        if self._table:
            self._data = self._response.load_table(self._table, self._extract_links)
        else:
            self._data = self._response.load_tables(self._tables)