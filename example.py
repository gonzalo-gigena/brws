from brws.endpoints.Boxscores.ByDate import ByDate
from brws.endpoints.types_ import Leagues


bydate = ByDate(9, 2, 2024, load=True,  save=False)
print(bydate.get_table())
