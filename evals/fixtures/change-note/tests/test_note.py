import unittest

from roombook import bookings
from roombook.db import connect
from roombook.seed import fill


class NoteTest(unittest.TestCase):
    def setUp(self):
        self.db = connect(":memory:")
        self.addCleanup(self.db.close)
        fill(self.db)

    def test_a_note_is_kept_with_the_booking(self):
        bookings.book(self.db, 1, 1, "2026-05-04T09:00", "2026-05-04T10:00", "Plan", "Bring the projector")
        self.assertEqual([b["note"] for b in bookings.for_day(self.db, 1, "2026-05-04")], ["Bring the projector"])

    def test_a_booking_without_a_note_has_an_empty_one(self):
        bookings.book(self.db, 1, 1, "2026-05-04T09:00", "2026-05-04T10:00", "Plan")
        self.assertEqual([b["note"] for b in bookings.for_day(self.db, 1, "2026-05-04")], [""])
