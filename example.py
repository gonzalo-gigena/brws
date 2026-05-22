from brws.endpoints.League.ScheduleByMonth import ScheduleByMonth
from brws.endpoints.Player.Summary import Summary
from brws.endpoints.Player.Tables import PlayersTable
from brws.endpoints.types_ import Leagues

# stats = Summary(Leagues.NATIONAL_BASKETBALL_ASSOCIATION, 2024, process=True)
# print(stats.get_table()[PlayersTable.TEAM_VS_TEAM])

month_schedule = ScheduleByMonth(Leagues.NATIONAL_BASKETBALL_ASSOCIATION, 3025, load=True, process=True)
print(month_schedule.get_table())
