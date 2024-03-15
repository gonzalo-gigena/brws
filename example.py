from brws.endpoints.League.Index import Index
from brws.endpoints.types_ import Leagues


stats = Index(load=True, save=False)
print(stats.get_table())
