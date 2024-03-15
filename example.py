from brws.endpoints.Playoffs.Leaders import Leaders
from brws.endpoints.types_ import Leagues

stats = Leaders(Leagues.NATIONAL_BASKETBALL_ASSOCIATION, 2023, load=True)
print(stats.get_table())
