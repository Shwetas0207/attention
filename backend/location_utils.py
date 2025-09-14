# Location validation logic

import os
from math import radians, sin, cos, sqrt, atan2
from dotenv import load_dotenv

load_dotenv()
OFFICE_LAT = float(os.getenv("OFFICE_LAT", "0"))
OFFICE_LON = float(os.getenv("OFFICE_LON", "0"))
RADIUS_METERS = float(os.getenv("RADIUS_METERS", "100"))

def haversine_distance(lat1, lon1, lat2, lon2):
    # returns distance in meters
    R = 6371000  # Earth radius in meters
    phi1 = radians(lat1)
    phi2 = radians(lat2)
    dphi = radians(lat2 - lat1)
    dlambda = radians(lon2 - lon1)

    a = sin(dphi/2)**2 + cos(phi1)*cos(phi2)*sin(dlambda/2)**2
    c = 2 * atan2(sqrt(a), sqrt(1-a))
    meters = R * c
    return meters

def is_within_office(lat, lon):
    d = haversine_distance(lat, lon, OFFICE_LAT, OFFICE_LON)
    return d <= RADIUS_METERS, d
