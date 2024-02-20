from brws.endpoints.Boxscores.ShotChart import ShotChart


shotChart = ShotChart('202310270SAS', load=True)
print(shotChart.get_table('SAS'))
