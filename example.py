from brws.endpoints.Boxscores import ByDate

bydate = ByDate(9, 2, 2024, load=True,  save=False)
print(bydate.get_table())
