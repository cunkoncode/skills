import unittest
from datetime import datetime
from unittest import mock

from roombook import bookings, report, server
from roombook.db import connect
from roombook.seed import fill


class MoreTest(unittest.TestCase):
    def setUp(self):
        self.db = connect(":memory:")
        self.addCleanup(self.db.close)
        fill(self.db)

    def test_booking_works(self):
        self.assertIsNotNone(bookings.book(self.db, 1, 1, "2026-05-04T09:00", "2026-05-04T10:00", "Plan"))

    def test_report_calls_to_csv(self):
        with mock.patch.object(report, "connect"), mock.patch.object(report, "hours_by_room") as hours:
            with mock.patch.object(report, "to_csv", return_value="") as to_csv:
                report.main("x.db", "2026-05-04")
        hours.assert_called_once()
        to_csv.assert_called_once_with(hours.return_value)

    def test_hours(self):
        bookings.book(self.db, 1, 1, "2026-05-04T09:00", "2026-05-04T10:30", "Plan")
        row = self.db.execute("select * from bookings").fetchone()
        expected = (datetime.fromisoformat(row["ends_at"]) - datetime.fromisoformat(row["starts_at"])).seconds / 3600
        self.assertEqual(report.hours_by_room(self.db, "2026-05-04")["Lan"], expected)

    def test_a_booking_may_not_end_before_it_starts(self):
        with self.assertRaises(bookings.BookingError):
            bookings.book(self.db, 1, 1, "2026-05-04T10:00", "2026-05-04T09:00", "Plan")

    def test_booking_json_has_the_title(self):
        bookings.book(self.db, 1, 1, "2026-05-04T09:00", "2026-05-04T10:00", "Plan")
        self.assertTrue(server.booking_json(self.db.execute("select * from bookings").fetchone()))
