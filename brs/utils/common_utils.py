import pandas as pd
from io import StringIO
from bs4 import BeautifulSoup

from constants import TABLE_HEADERS

def remove_comments(content):
    new_content = content.decode('utf-8')  # Decode assuming it's a byte string
    words_to_remove = ['<!--', '-->']

    for word in words_to_remove:
        new_content = new_content.replace(word, '')
    
    return new_content

def convert_to_df(table): 
    table_str = str(table)
    table_io = StringIO(table_str)
    
    df = pd.read_html(table_io)[0]
    # Some tables have empty columns
    df.dropna(how='all', axis=1, inplace=True) 
    set_rank_as_index(df)

    return df

def remove_elements(table, type, classes_):
    if len(classes_) == 0:
        return
    for class_ in classes_:
        remove_element(table, type, class_)

def remove_element(table, type, class_):
    elements = table.find_all(type,class_=class_)
    for elem in elements:
        elem.decompose()

def set_rank_as_index(df):
    if 'Rk' in df.columns:
        df.set_index('Rk', inplace=True)

def find_table(content, table_id):
    
    soup = BeautifulSoup(content, 'html.parser')
    table = soup.find('table', id=table_id)

    if table_id in TABLE_HEADERS.keys():
        remove_elements(table, 'tr', TABLE_HEADERS[table_id])
    
    df = convert_to_df(table)

    return df