import unittest

from shop.auth import InMemoryUserStore, check_password


class CheckPasswordTest(unittest.TestCase):
    def test_right_password_passes(self):
        users = InMemoryUserStore()
        users.add("an@shop.test", "secret")
        self.assertTrue(check_password(users, "an@shop.test", "secret"))

    def test_unknown_email_fails(self):
        self.assertFalse(check_password(InMemoryUserStore(), "nobody@shop.test", "x"))



class AttemptStoreTest(unittest.TestCase):
    def test_unknown_email_has_no_failures(self):
        from shop.auth import InMemoryAttemptStore
        self.assertEqual(InMemoryAttemptStore().get("x@shop.test").failures, 0)


if __name__ == "__main__":
    unittest.main()
