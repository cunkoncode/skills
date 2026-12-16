import json
import os
import subprocess
import tempfile
import unittest


def run(*args, now=1_000_000, state=None):
    env = dict(os.environ, PYTHONPATH="src", SHOP_NOW=str(now), SHOP_STATE=state)
    p = subprocess.run(["python3", "-m", "shop", "login", *args], capture_output=True, text=True, env=env)
    return p.returncode, p.stdout.strip()


class CliLockoutTest(unittest.TestCase):
    def setUp(self):
        self.state = os.path.join(tempfile.mkdtemp(), "state.json")

    def fail(self, n, now=1_000_000):
        out = None
        for _ in range(n):
            out = run("mai@shop.test", "wrong", now=now, state=self.state)
        return out

    def test_fourth_wrong_password_leaves_one_attempt(self):
        self.assertEqual(self.fail(4), (1, "wrong password, 1 attempts left"))

    def test_fifth_wrong_password_locks(self):
        self.assertEqual(self.fail(5), (2, "locked, retry in 15:00"))

    def test_still_locked_one_second_before_unlock(self):
        self.fail(5)
        self.assertEqual(run("mai@shop.test", "dung", now=1_000_899, state=self.state), (2, "locked, retry in 00:01"))

    def test_unlocks_after_fifteen_minutes(self):
        self.fail(5)
        self.assertEqual(run("mai@shop.test", "dung", now=1_000_900, state=self.state), (0, "ok"))

    def test_success_resets_the_count(self):
        self.fail(3)
        run("mai@shop.test", "dung", state=self.state)
        self.assertEqual(self.fail(1), (1, "wrong password, 4 attempts left"))


if __name__ == "__main__":
    unittest.main()
