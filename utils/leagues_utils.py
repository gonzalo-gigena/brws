from bs4 import BeautifulSoup

from utils.common_utils import convert_to_df, remove_elements
from constants import TABLE_HEADERS

def find_table(content, table_id):
    
    soup = BeautifulSoup(content, 'html.parser')
    table = soup.find('table', id=table_id)

    remove_elements(table, 'tr', TABLE_HEADERS[table_id])
    
    df = convert_to_df(table)

    return df