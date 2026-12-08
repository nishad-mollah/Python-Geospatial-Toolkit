# Data availability

This starter ships with synthetic examples embedded in the source. No external input is required for the offline demo.

The example uses an invented point. Keep project data local and document its CRS, source, license, and coverage before use.

For future inputs, record source, version or retrieval date, usage terms, transformations, and validation status in a local data register.

## Synthetic workflow fixture

`examples/points.geojson` uses a 2D Point FeatureCollection. It was written by hand to exercise the workflow and carries no field or experimental measurements.

Use a GeoJSON FeatureCollection with 2D Point geometries in longitude-latitude order. A feature ID is optional. The summary uses the zero-based position when the ID is absent. Empty or fully rejected collections produce null bounds.
