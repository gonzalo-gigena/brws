from datetime import datetime

#TODO remove in the futture
REMOVE_DEFAULT = [
    ('tr', {'class': 'thead'}),
    ('tr', {'class': 'over_header'}),
    ('tr', {'class': 'blank_table partial_table'}),
    ('tr', {'class': 'over_header thead'}),
    ('tfoot', None),
]

SEASON_END_YEAR = datetime.now().year if datetime.now().month <= 9 else datetime.now().year + 1

FIRST_SEASON_YEAR = 1947

STORAGE_DIRECTORY = './storage'

SLEEP_TIME = 70
