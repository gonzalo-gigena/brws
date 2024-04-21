from brws.endpoints.Playoffs.Summary import Summary
from brws.endpoints.Playoffs.Tables import SummaryTables
from brws.endpoints.types_ import Leagues

stats = Summary(Leagues.NATIONAL_BASKETBALL_ASSOCIATION, 2024, load=True)
print(stats.get_table()[SummaryTables.SERIES])
