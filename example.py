from brws.endpoints.Boxscores.Stats import Stats

stats = Stats('202310240DEN', load=True)
print(stats.get_table('basic'))
print(stats.get_table('advanced'))
print(stats.get_table('scores'))
