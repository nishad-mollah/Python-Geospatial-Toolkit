# Python Geospatial Toolkit

**Experimental toolkit with an offline GeoJSON check**

The methodology below is a proposed design. The runnable example uses synthetic inputs.

## Research question

Can lightweight input checks catch coordinate errors before they contaminate downstream spatial analysis?

## Proposed workflow

Validate 2D GeoJSON points for coordinate order, finiteness, and longitude and latitude bounds. Keep each validator independent and report the failed rule directly. Extend the toolkit with separate checks for collections and project-specific projected coordinates as needed.

## Validation and uncertainty

Exercise valid boundary coordinates, out-of-range coordinates, and invalid types. Coordinate range checks can catch some axis swaps. Ambiguous swaps require additional context such as a study-area boundary.

## Prototype scope

The runnable demo checks an invented longitude-latitude point using the Python standard library.

## Next milestone

Add collection-level validation with feature identifiers and explicit error reporting for each rejected feature.

## Run the workflow

Audit a 2D GeoJSON point FeatureCollection and report invalid feature IDs, valid counts, and ordinary minimum/maximum coordinate bounds. Bounds are descriptive and may span nearly 360 degrees for points near the antimeridian.

The default input is the bundled synthetic sample. Pass a path to run against another file with the same format.

```sh
python workflow.py
python workflow.py examples/points.geojson
python -m unittest -v
```

The JSON report is written to standard output. Save it locally with `python workflow.py > report.json`. Keep any output derived from unpublished inputs in an ignored directory.

## Run the demo

The offline example uses Python 3.8 or later and the standard library.

```sh
python -m pip install -r requirements.txt
python demo.py
```

The console output illustrates behavior with synthetic values.

## Repository layout

| Path | Purpose |
| --- | --- |
| `workflow.py` | Command-line input and reporting workflow |
| `examples/` | Synthetic input with documented schema |
| `test_workflow.py` | Tests for the sample and a boundary case |
| `demo.py` | Runnable synthetic example |
| `requirements.txt` | Python dependency declaration |
| `DATA.md` | Input and provenance notes |
| `data/`, `outputs/`, `private/` | Optional local directories ignored by Git |

## Data availability

The runnable examples supply their own synthetic values. See [DATA.md](DATA.md) for the planned inputs and provenance requirements.
