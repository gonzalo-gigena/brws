from brws.endpoints.Boxscores.ByDate import ByDate
from brws.endpoints.Boxscores.ShotChart import ShotChart
from brws.endpoints.Boxscores.Stats import Stats
from brws.endpoints.League.Coaches import Coaches
from brws.endpoints.League.ScheduleByMonth import ScheduleByMonth
from brws.endpoints.types_ import Leagues


stats = Coaches(Leagues.NATIONAL_BASKETBALL_ASSOCIATION, 2024, load=True,  save=False)

