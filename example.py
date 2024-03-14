from brws.endpoints.Boxscores.Stats import Stats
from brws.endpoints.League.ScheduleByMonth import ScheduleByMonth
from brws.endpoints.types_ import Leagues


stats = Stats('202304110LAL', load=True,  save=False)

print(stats.get_tables())
