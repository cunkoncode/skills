# roombook for several buildings

## Summary

roombook books the rooms of one office building. The proposal is one service that all our buildings share.

## Today

- Rooms, users and bookings are in one SQLite file (`roombook/db.py`).
- A room has a name and a number of seats, and no building.
- Facilities gets a weekly report of the hours for each room (`roombook/report.py`).

## Future

- Certain: three buildings (the user said so).
- Possible: buildings in another time zone.

## Parts

| Part | Status |
|---|---|
| Rooms belong to a building | clear |
| Who may book in which building | to decide |
| Times in more than one time zone | nobody knows yet |
| A report for each building | clear |

## Questions to decide

1. May someone book a room in another building? I recommend yes.
2. Does each building get its own admin? I recommend yes.

## What nobody knows yet

- Whether a building in another time zone will come. Management knows more in June.
