from brws.endpoints.Boxscores.ByDate import ByDate
from brws.endpoints.types_ import Leagues


bydate = ByDate(3, 2, 2024, load=True,  save=True, rewrite=True)
print(bydate.get_table())
