from brws.endpoints.League.ScheduleByMonth import ScheduleByMonth
from brws.endpoints.types_ import Leagues


bydate = ScheduleByMonth(Leagues.BASKETBALL_ASSOCIATION_OF_AMERICA, 1947, 'december', load=True,  save=False)
print(bydate.get_table())
