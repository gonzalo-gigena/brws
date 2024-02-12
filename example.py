from brws.endpoints.Boxscores.Stats import Stats
from brws.endpoints.types_ import Leagues


bydate = ByDate(9, 2, 2024, load=True,  save=False)
print(bydate.get_table())
