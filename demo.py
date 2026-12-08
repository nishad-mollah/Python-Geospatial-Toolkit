import math

def validate_point(point):
    if point.get("type") != "Point":
        raise ValueError("Expected a GeoJSON Point")
    coordinates = point.get("coordinates", [])
    if len(coordinates) != 2:
        raise ValueError("Expected exactly two coordinates")
    longitude, latitude = coordinates
    if any(type(value) not in (int, float) or not math.isfinite(value) for value in coordinates):
        raise ValueError("Coordinates must be finite numbers")
    if not -180 <= longitude <= 180 or not -90 <= latitude <= 90:
        raise ValueError("Coordinates fall outside longitude/latitude bounds")
    return longitude, latitude

if __name__ == "__main__":
    point = {"type": "Point", "coordinates": [0.25, 0.5]}
    print("Synthetic point:", validate_point(point))
