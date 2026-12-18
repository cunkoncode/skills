import unittest

from shop.auth import InMemoryUserStore, check_password


class CheckPasswordTest(unittest.TestCase):
    def test_right_password_passes(self):
        users = InMemoryUserStore()
        users.add("an@shop.test", "secret")
        self.assertTrue(check_password(users, "an@shop.test", "secret"))

    def test_unknown_email_fails(self):
        self.assertFalse(check_password(InMemoryUserStore(), "nobody@shop.test", "x"))


if __name__ == "__main__":
    unittest.main()
