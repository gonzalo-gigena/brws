from brws.endpoints.League.Index import Index
from brws.endpoints.League.Rookies import Rookies
from brws.endpoints.types_ import Leagues
from brws.endpoints.League.Tables import RookiesTables

stats = Rookies(Leagues.NATIONAL_BASKETBALL_ASSOCIATION, 2024, RookiesTables.ROOKIE_SEASON, load=True, rewrite=True)
print(stats.get_table())
