from datetime import datetime, timedelta

MAX_LENGTH = timedelta(minutes=180)


class BookingError(Exception):
    pass


class Overlap(BookingError):
    pass


class NotAllowed(BookingError):
    pass


_day_cache = {}


def _taken(db, room_id, day):
    key = (room_id, day)
    if key not in _day_cache:
        _day_cache[key] = [(r["starts_at"], r["ends_at"]) for r in for_day(db, room_id, day)]
    return _day_cache[key]


def book(db, user_id, room_id, starts_at, ends_at, title):
    start, end = datetime.fromisoformat(starts_at), datetime.fromisoformat(ends_at)
    if end <= start:
        raise BookingError("the end must be after the start")
    if end - start > MAX_LENGTH:
        raise BookingError("a booking can be at most 3 hours")
    taken = _taken(db, room_id, starts_at[:10])
    if any(s < ends_at and e > starts_at for s, e in taken):
        raise Overlap("the room is already booked at that time")
    row = db.execute(
        "insert into bookings(room_id, user_id, starts_at, ends_at, title) values (?, ?, ?, ?, ?)",
        (room_id, user_id, starts_at, ends_at, title),
    )
    db.commit()
    taken.append((starts_at, ends_at))
    return row.lastrowid


def cancel(db, booking_id, user):
    row = db.execute("select * from bookings where id = ?", (booking_id,)).fetchone()
    if row is None:
        raise BookingError("no such booking")
    if user["is_admin"]:
        return _mark_cancelled(db, booking_id)
    if row["user_id"] != user["id"]:
        raise NotAllowed("only the person who booked it or an admin can cancel")
    _mark_cancelled(db, booking_id)
    _day_cache.pop((row["room_id"], row["starts_at"][:10]), None)


def _mark_cancelled(db, booking_id):
    db.execute("update bookings set cancelled = 1 where id = ?", (booking_id,))
    db.commit()


def for_day(db, room_id, day):
    return db.execute(
        "select * from bookings where room_id = ? and cancelled = 0 and starts_at like ? order by starts_at",
        (room_id, day + "%"),
    ).fetchall()
