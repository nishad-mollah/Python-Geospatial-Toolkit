"""Run the Python-Geospatial-Toolkit workflow on a local input file."""

import argparse
import json
from pathlib import Path

from demo import validate_point


def summarize(document):
    if not isinstance(document, dict) or document.get("type") != "FeatureCollection":
        raise ValueError("Expected a GeoJSON FeatureCollection")
    features = document.get("features")
    if not isinstance(features, list):
        raise ValueError("FeatureCollection.features must be a list")

    valid, invalid = [], []
    for index, feature in enumerate(features):
        identifier = feature.get("id", index) if isinstance(feature, dict) else index
        try:
            if not isinstance(feature, dict) or feature.get("type") != "Feature":
                raise ValueError("Expected a Feature")
            geometry = feature.get("geometry")
            if not isinstance(geometry, dict) or not isinstance(geometry.get("coordinates"), list):
                raise ValueError("Expected a geometry with a coordinate array")
            valid.append(validate_point(geometry))
        except ValueError as error:
            invalid.append({"index": index, "id": identifier, "error": str(error)})

    bounds = None
    if valid:
        longitude, latitude = zip(*valid)
        bounds = [min(longitude), min(latitude), max(longitude), max(latitude)]
    return {"valid_count": len(valid), "invalid": invalid, "bbox": bounds}


SAMPLE = Path(__file__).parent / "examples" / "points.geojson"


def load_input(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, nargs="?", default=SAMPLE)
    parser.add_argument("--strict", action="store_true", help="Exit with status 1 if issues are found.")
    args = parser.parse_args()
    try:
        result = summarize(load_input(args.input))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (OSError, ValueError) as error:
        parser.exit(2, f"Input error: {error}\n")
    return int(args.strict and bool(result["invalid"]))


if __name__ == "__main__":
    raise SystemExit(main())
