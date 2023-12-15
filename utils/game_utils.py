from bs4 import BeautifulSoup

from utils.common_utils import convert_to_df, remove_elements

def find_table(content):
    
    soup = BeautifulSoup(content, 'html.parser')
    table = soup.find('table', id='schedule')

    #remove headers inside the table 
    remove_elements(table, 'tr', 'thead')
    df = convert_to_df(table)

    return df