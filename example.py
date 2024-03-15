from brws.endpoints.League.Leaders import Leaders
from brws.endpoints.League.ScheduleByMonth import ScheduleByMonth
from brws.endpoints.types_ import Leagues


stats = Leaders(Leagues.NATIONAL_BASKETBALL_ASSOCIATION, 2024, load=True,  save=False)
print(stats.get_table())
