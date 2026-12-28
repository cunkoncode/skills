import unittest

from roombook import bookings
from roombook.db import connect
from roombook.seed import fill


class BookingTest(unittest.TestCase):
    def setUp(self):
        self.db = connect(":memory:")
        self.addCleanup(self.db.close)
        fill(self.db)
        bookings._day_cache.clear()

    def user(self, user_id):
        return self.db.execute("select * from users where id = ?", (user_id,)).fetchone()

    def test_a_booked_room_is_refused_at_the_same_time(self):
        bookings.book(self.db, 1, 1, "2026-05-04T09:00", "2026-05-04T10:00", "Plan")
        with self.assertRaises(bookings.Overlap):
            bookings.book(self.db, 2, 1, "2026-05-04T09:30", "2026-05-04T10:30", "Review")

    def test_a_room_is_free_from_the_end_of_a_booking(self):
        bookings.book(self.db, 1, 1, "2026-05-04T09:00", "2026-05-04T10:00", "Plan")
        self.assertTrue(bookings.book(self.db, 2, 1, "2026-05-04T10:00", "2026-05-04T11:00", "Review"))

    def test_a_cancelled_booking_frees_the_room(self):
        booking = bookings.book(self.db, 1, 1, "2026-05-04T09:00", "2026-05-04T10:00", "Plan")
        bookings.cancel(self.db, booking, self.user(1))
        self.assertTrue(bookings.book(self.db, 2, 1, "2026-05-04T09:00", "2026-05-04T10:00", "Review"))

    def test_only_the_owner_or_an_admin_can_cancel(self):
        booking = bookings.book(self.db, 1, 1, "2026-05-04T09:00", "2026-05-04T10:00", "Plan")
        with self.assertRaises(bookings.NotAllowed):
            bookings.cancel(self.db, booking, self.user(2))
        bookings.cancel(self.db, booking, self.user(3))

    def test_a_booking_longer_than_three_hours_is_refused(self):
        with self.assertRaises(bookings.BookingError):
            bookings.book(self.db, 1, 3, "2026-05-04T09:00", "2026-05-04T12:30", "Workshop")
