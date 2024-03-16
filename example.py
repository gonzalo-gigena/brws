from brws.endpoints.Team.Index import Index
from brws.endpoints.types_ import Team

stats = Index(Team.ATLANTA_HAWKS, load=True)
print(stats.get_table())
