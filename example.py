from brws.endpoints.Team.Honors import Honors
from brws.endpoints.Team.Tables import HonorsTable
from brws.endpoints.types_ import Team

stats = Honors(Team.ATLANTA_HAWKS, HonorsTable.HALL_OF_FAME, load=True)
print(stats.get_table())
