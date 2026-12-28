"""Hours each room is booked in a week, as CSV: python3 -m roombook.report roombook.db 2026-05-04

REPORT_TO takes one or more addresses, separated by commas. Without it the report is printed.
"""
import os
import sys
from datetime import date, datetime, timedelta

from roombook import mail
from roombook.db import connect


def hours_by_room(db, monday):
    first = date.fromisoformat(monday)
    last = first + timedelta(days=7)
    rows = db.execute(
        "select r.name, b.starts_at, b.ends_at from bookings b join rooms r on r.id = b.room_id"
        " where b.cancelled = 0 and b.starts_at >= ? and b.starts_at < ?",
        (first.isoformat(), last.isoformat()),
    ).fetchall()
    hours = {}
    for r in rows:
        length = datetime.fromisoformat(r["ends_at"]) - datetime.fromisoformat(r["starts_at"])
        hours[r["name"]] = hours.get(r["name"], 0) + length.total_seconds() / 3600
    return hours


def to_csv(hours):
    return "room,hours\n" + "".join(f"{name},{h:.1f}\n" for name, h in sorted(hours.items()))


def main(path, monday):
    text = to_csv(hours_by_room(connect(path), monday))
    to = [a.strip() for a in os.environ.get("REPORT_TO", "").split(",") if a.strip()]
    for address in to:
        mail.send(address, f"Room usage, week of {monday}", text)
    if not to:
        print(text, end="")


if __name__ == "__main__":
    main(*sys.argv[1:3])
