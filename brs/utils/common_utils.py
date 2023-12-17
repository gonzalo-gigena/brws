import pandas as pd
from io import StringIO
from bs4 import BeautifulSoup

from constants import CONFIG

def remove_comments(content):
    new_content = content.decode('utf-8')  # Decode assuming it's a byte string
    words_to_remove = ['<!--', '-->']

    for word in words_to_remove:
        new_content = new_content.replace(word, '')
    
    return new_content

def convert_to_df(table, columns): 
    table_str = str(table)
    table_io = StringIO(table_str)
    
    df = pd.read_html(table_io)[0]
    
    # Some tables have empty columns
    df.dropna(how='all', axis=1, inplace=True) 
    
    print(get_columns(table))
    #df.columns = columns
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

def get_columns(table):
    columns=[]
    elements = table.find_all('th', attrs={"scope" : "col"})
    for elem in elements:
        column = elem.text
        if column == '\xa0':
            columns.append(' ')
        else:
            columns.append(column)
    return ','.join(columns)

def find_table(content, table_id):
    soup = BeautifulSoup(content, 'html.parser')
    table = soup.find('table', id=table_id)
    
    remove_elements(table, 'tr', CONFIG[table_id]["HEADERS"])

    columns = CONFIG[table_id]["COLUMNS"].split(',')
    df = convert_to_df(table,columns)

    return df