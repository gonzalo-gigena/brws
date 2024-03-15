from brws.endpoints.League.Index import Index
from brws.endpoints.League.Rookies import Rookies
from brws.endpoints.Playoffs.Schedule import Schedule
from brws.endpoints.types_ import Leagues
from brws.endpoints.League.Tables import RookiesTables

stats = Schedule(Leagues.NATIONAL_BASKETBALL_ASSOCIATION, 2023, load=True)
print(stats.get_table())
