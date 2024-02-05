from brws.endpoints.League.Leaders import Leaders
from brws.endpoints.types_ import Leagues


leaders = Leaders(Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA, 1947, load=True)
print(leaders.get_table())

leaders = Leaders(Leagues.NATIONAL_BASKETBALL_ASSOCIATION, 2023, load=True)
print(leaders.get_table())