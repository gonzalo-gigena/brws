from brws.endpoints.Boxscores.ShotChart import ShotChart


shotChart = ShotChart('202402040OKC', load=True)
print(shotChart.get_table('OKC'))
