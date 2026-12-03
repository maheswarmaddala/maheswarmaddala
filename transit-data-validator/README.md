# Transit Data Validator

A portfolio demonstration of common transit data-quality checks using Python and CSV.

**Important:** The included data is synthetic sample data. This is independent practice code, not company code and contains no customer information.

## Run
```bash
python validate_transit.py
```

You can pass another CSV path:
```bash
python validate_transit.py path/to/stops.csv
```

Required columns: stop_id, stop_name, latitude, longitude, route_id.

Checks for blank required values, duplicate stop IDs, and coordinates outside valid geographic ranges. Uses only Python's standard library.
