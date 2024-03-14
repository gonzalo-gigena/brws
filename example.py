from brws.endpoints.Boxscores.ByDate import ByDate
from brws.endpoints.Boxscores.ShotChart import ShotChart
from brws.endpoints.Boxscores.Stats import Stats
from brws.endpoints.League.ScheduleByMonth import ScheduleByMonth
from brws.endpoints.types_ import Leagues


stats = ByDate(27, 10, 2023, load=True,  save=False)

