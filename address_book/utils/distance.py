"""
distance.py
=============

This module provides utility function for calculating haversine distance between two coordinates.

Functions:
----------
- haversine(lat1 : float , long1 : float , lat2 : float , long2 : float) -> float
    Compute the haversine distance between two coordinates.

Usage Example:
--------------
>>> from utils.distance import haversine
>>> haversine(12, 18, 12, 18)
0.0

Notes:
------
- If the coordinates are the same, the distance is zero.
- If the coordinates are different, the distance is calculated using the haversine formula.
"""

from math import radians , sin , cos , sqrt , atan2

def haversine(lat1: float , long1: float , lat2: float , long2: float) -> float:
    """
    Haversine formula to calculate the distance between two points on the Earth's surface.
    """
    R = 6371 # Earth radius in kilometers
    lat1, long1, lat2, long2 = map(radians , [lat1,long1,lat2,long2]) # convert degrees to radians
    delta_lat = lat2 - lat1 # difference in latitude
    delta_long = long2 - long1 # difference in longitude

    a = sin(delta_lat/2)**2 +  cos(lat1) * cos(lat2) * sin(delta_long/2)**2 # haversine formula
    c = 2 * atan2(sqrt(a),sqrt(1-a)) # angular distance in radians
    return R * c # convert to distance in kilometers
    
