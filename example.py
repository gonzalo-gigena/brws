from brws.endpoints.Team.Franchise import Franchises
from brws.endpoints.Team.Honors import Honors
from brws.endpoints.Team.Tables import HonorsTable
from brws.endpoints.types_ import Team

stats = Franchises(load=True)
print(stats.get_table())
