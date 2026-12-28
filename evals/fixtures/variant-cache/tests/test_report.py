import unittest

from roombook import bookings, report
from roombook.db import connect
from roombook.seed import fill


class ReportTest(unittest.TestCase):
    def test_hours_are_added_up_for_each_room(self):
        db = connect(":memory:")
        self.addCleanup(db.close)
        fill(db)
        bookings._day_cache.clear()
        bookings.book(db, 1, 1, "2026-05-04T09:00", "2026-05-04T10:30", "Plan")
        bookings.book(db, 2, 1, "2026-05-05T09:00", "2026-05-05T10:00", "Review")
        self.assertEqual(report.to_csv(report.hours_by_room(db, "2026-05-04")), "room,hours\nLan,2.5\n")
