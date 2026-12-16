import unittest

from shop.auth import InMemoryAttemptStore, InMemoryUserStore, LoginService


class FakeClock:
    def __init__(self, t: float = 1_000_000.0) -> None:
        self.t = t

    def now(self) -> float:
        return self.t

    def advance(self, seconds: float) -> None:
        self.t += seconds


def service():
    users = InMemoryUserStore()
    users.add("mai@shop.test", "dung")
    users.add("an@shop.test", "secret")
    clock = FakeClock()
    return LoginService(users, InMemoryAttemptStore(), clock), clock


def fail(svc, email="mai@shop.test", times=1):
    result = None
    for _ in range(times):
        result = svc.login(email, "wrong")
    return result


class LoginLockoutTest(unittest.TestCase):
    def test_fourth_wrong_password_leaves_one_attempt(self):
        svc, _ = service()
        r = fail(svc, times=4)
        self.assertEqual((r.ok, r.reason, r.attempts_left), (False, "wrong_password", 1))

    def test_fifth_wrong_password_locks_for_fifteen_minutes(self):
        svc, _ = service()
        r = fail(svc, times=5)
        self.assertEqual((r.ok, r.reason, r.retry_after_s), (False, "locked", 900))

    def test_right_password_one_second_before_unlock_is_still_locked(self):
        svc, clock = service()
        fail(svc, times=5)
        clock.advance(899)
        r = svc.login("mai@shop.test", "dung")
        self.assertEqual((r.ok, r.reason, r.retry_after_s), (False, "locked", 1))

    def test_right_password_after_fourteen_minutes_logs_in(self):
        svc, clock = service()
        fail(svc, times=5)
        clock.advance(840)
        self.assertTrue(svc.login("mai@shop.test", "dung").ok)

    def test_successful_login_resets_the_count(self):
        svc, _ = service()
        fail(svc, times=3)
        self.assertTrue(svc.login("mai@shop.test", "dung").ok)
        r = fail(svc)
        self.assertEqual(r.attempts_left, 4)

    def test_lock_on_one_account_does_not_block_another(self):
        svc, _ = service()
        fail(svc, times=5)
        self.assertTrue(svc.login("an@shop.test", "secret").ok)


if __name__ == "__main__":
    unittest.main()
