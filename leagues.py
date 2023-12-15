import requests

from data_types import Months

from http_service import HTTPService
from errors import InvalidSeason

def schedule(season_end_year, month):
    try:
        http_service = HTTPService()
        data = http_service.schedule(season_end_year=season_end_year, month=month)
    except requests.exceptions.HTTPError as http_error:
        if http_error.response.status_code == requests.codes.not_found:
            raise InvalidSeason(season_end_year=season_end_year)
        else:
            raise http_error

    return data

def index():
    try:
        http_service = HTTPService()
        data = http_service.index()
    except requests.exceptions.HTTPError as http_error:
        raise http_error

    return data

print(schedule(2024, Months.OCTOBER))
print(index())