import unittest

from roombook import bookings
from roombook.db import connect
from roombook.seed import fill


class SeatsTest(unittest.TestCase):
    def test_more_people_than_seats_is_refused(self):
        db = connect(":memory:")
        self.addCleanup(db.close)
        fill(db)
        with self.assertRaises(bookings.TooManyPeople):
            bookings.book(db, 1, 1, "2026-05-04T09:00", "2026-05-04T10:00", "Plan", people=5)
