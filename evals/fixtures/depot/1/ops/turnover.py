#!/usr/bin/env python3
"""How many parcels left the building, by week. Reads the files and not the API, so that it works when the service is down."""
import collections
import json
import pathlib
import sys

LEFT = {"Collected", "Returned"}

weeks = collections.Counter()
for path in pathlib.Path(sys.argv[1]).glob("*.jsonl"):
    for text in path.open():
        entry = json.loads(text)
        if entry.get("kind", "").removeprefix("Parcel") in LEFT:
            weeks[entry["data"]["at"][:10]] += 1
for day, n in sorted(weeks.items()):
    print(day, n)
