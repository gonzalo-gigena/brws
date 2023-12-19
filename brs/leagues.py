import requests

from data_types import Months,PlayerStatsTables, StandingsTables

from utils.http_service import HTTPService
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

def player_stats(table_id, season_end_year):
    try:
        http_service = HTTPService()
        data = http_service.player_stats(table_id=table_id, season_end_year=season_end_year)
    except requests.exceptions.HTTPError as http_error:
        raise http_error

    return data

def coaches(season_end_year):
    try:
        http_service = HTTPService()
        data = http_service.coaches(season_end_year=season_end_year)
    except requests.exceptions.HTTPError as http_error:
        raise http_error

    return data

def standings(table_id, season_end_year):
    try:
        http_service = HTTPService()
        data = http_service.standings(table_id=table_id, season_end_year=season_end_year)
    except requests.exceptions.HTTPError as http_error:
        raise http_error

    return data


#print(schedule(2024, Months.OCTOBER))
#print(index())
#print(coaches(2024))

for enum in PlayerStatsTables:
    print(enum)
    print(player_stats(enum, 2024))
    print()

#for enum in StandingsTables:
#    print(enum)
#    print(standings(enum, 2024))
#    print()