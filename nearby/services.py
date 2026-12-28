import math
import requests


# Overpass API servers

OVERPASS_SERVERS = [
    "https://overpass.kumi.systems/api/interpreter",
    "https://overpass-api.de/api/interpreter",
]


# =========================================
# CALCULATE DISTANCE
# =========================================

def calculate_distance(lat1, lon1, lat2, lon2):

    earth_radius = 6371

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)

    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    difference_lat = lat2 - lat1
    difference_lon = lon2 - lon1

    a = (
        math.sin(difference_lat / 2) ** 2
        + math.cos(lat1)
        * math.cos(lat2)
        * math.sin(difference_lon / 2) ** 2
    )

    a = min(1, max(0, a))

    c = 2 * math.atan2(
        math.sqrt(a),
        math.sqrt(1 - a)
    )

    return round(earth_radius * c, 2)


# =========================================
# CONNECT TO OVERPASS API
# =========================================

def request_overpass(query):

    headers = {
        "User-Agent": "Sachet-Student-Project/1.0",
        "Accept": "application/json"
    }

    for server in OVERPASS_SERVERS:

        try:

            print("CONNECTING TO:", server)

            response = requests.get(
                server,
                params={"data": query},
                headers=headers,
                timeout=(5, 30)
            )

            print("HTTP STATUS:", response.status_code)

            response.raise_for_status()

            data = response.json()

            if "elements" not in data or data.get("remark"):

                raise requests.RequestException(
                    "Incomplete Overpass response."
                )

            print("OVERPASS CONNECTION SUCCESSFUL")

            return data

        except requests.RequestException as error:

            print("SERVER FAILED:", server)

            print("ERROR TYPE:", type(error).__name__)


    raise requests.RequestException(
        "All Overpass servers are currently unavailable."
    )


# =========================================
# FIND NEARBY EMERGENCY SERVICES
# =========================================

def find_nearby_services(
    latitude,
    longitude,
    category="all",
    radius=5000
):

    allowed_categories = [
        "hospital",
        "police",
        "pharmacy"
    ]

    if category == "all":

        categories = allowed_categories

    elif category in allowed_categories:

        categories = [category]

    else:

        raise ValueError("Invalid service category")


    # Build search query

    query_parts = []

    for service in categories:

        query_parts.append(
            f'nwr["amenity"="{service}"]'
            f'(around:{radius},{latitude},{longitude});'
        )


    query = (
        '[out:json][timeout:20];'
        '('
        + ''.join(query_parts)
        + ');'
        'out center;'
    )


    # Retrieve data from Overpass

    data = request_overpass(query)

    results = []


    # Process emergency services

    for element in data.get("elements", []):

        tags = element.get("tags", {})

        center = element.get("center", {})

        service_lat = element.get(
            "lat",
            center.get("lat")
        )

        service_lon = element.get(
            "lon",
            center.get("lon")
        )

        if service_lat is None or service_lon is None:

            continue


        distance = calculate_distance(
            latitude,
            longitude,
            service_lat,
            service_lon
        )


        results.append({

            "id": f"{element['type']}-{element['id']}",

            "name": tags.get(
                "name",
                "Unnamed " + tags.get("amenity", "service")
            ),

            "category": tags.get("amenity", ""),

            "latitude": service_lat,

            "longitude": service_lon,

            "distance": distance,

            "phone": tags.get(
                "contact:phone",
                tags.get("phone", "")
            ),

            "website": tags.get(
                "contact:website",
                tags.get("website", "")
            ),

            "address": tags.get(
                "addr:full",
                tags.get("addr:street", "")
            ),

        })


    # Sort services from nearest to farthest

    results.sort(
        key=lambda service: service["distance"]
    )

    return results