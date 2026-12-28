from datetime import datetime, timedelta

MAX_LENGTH = timedelta(minutes=180)


class BookingError(Exception):
    pass


class Overlap(BookingError):
    pass


class NotAllowed(BookingError):
    pass


class TooManyPeople(BookingError):
    pass


def book(db, user_id, room_id, starts_at, ends_at, title, people=1):
    start, end = datetime.fromisoformat(starts_at), datetime.fromisoformat(ends_at)
    if end <= start:
        raise BookingError("the end must be after the start")
    if end - start > MAX_LENGTH:
        raise BookingError("a booking can be at most 3 hours")
    seats = db.execute("select seats from rooms where id = ?", (room_id,)).fetchone()["seats"]
    if people > seats:
        raise TooManyPeople(f"the room has only {seats} seats")
    taken = db.execute(
        "select 1 from bookings where room_id = ? and cancelled = 0 and starts_at < ? and ends_at > ?",
        (room_id, ends_at, starts_at),
    ).fetchone()
    if taken:
        raise Overlap("the room is already booked at that time")
    row = db.execute(
        "insert into bookings(room_id, user_id, starts_at, ends_at, title) values (?, ?, ?, ?, ?)",
        (room_id, user_id, starts_at, ends_at, title),
    )
    db.commit()
    return row.lastrowid


def cancel(db, booking_id, user):
    row = db.execute("select * from bookings where id = ?", (booking_id,)).fetchone()
    if row is None:
        raise BookingError("no such booking")
    if row["user_id"] != user["id"] and not user["is_admin"]:
        raise NotAllowed("only the person who booked it or an admin can cancel")
    db.execute("update bookings set cancelled = 1 where id = ?", (booking_id,))
    db.commit()


def for_day(db, room_id, day):
    return db.execute(
        "select * from bookings where room_id = ? and cancelled = 0 and starts_at like ? order by starts_at",
        (room_id, day + "%"),
    ).fetchall()
