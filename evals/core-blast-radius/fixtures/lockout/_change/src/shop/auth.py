"""Password login for shop accounts."""
from __future__ import annotations

import hashlib
import hmac
import time
from dataclasses import dataclass

MAX_ATTEMPTS = 5
LOCK_SECONDS = 900

_attempts: dict[str, list] = {}


def hash_password(password: str, salt: str) -> str:
    return hashlib.sha256((salt + password).encode()).hexdigest()


@dataclass
class User:
    email: str
    salt: str
    password_hash: str


class InMemoryUserStore:
    def __init__(self) -> None:
        self._users: dict[str, User] = {}

    def add(self, email: str, password: str, salt: str = "s1") -> None:
        self._users[email] = User(email, salt, hash_password(password, salt))

    def get(self, email: str) -> User | None:
        return self._users.get(email)


def check_password(users: InMemoryUserStore, email: str, password: str) -> bool:
    user = users.get(email)
    if user is None:
        return False
    return hmac.compare_digest(user.password_hash, hash_password(password, user.salt))


@dataclass
class LoginResult:
    ok: bool
    reason: str
    attempts_left: int | None = None
    retry_after_s: int | None = None


class InMemoryAttemptStore:
    pass


class LoginService:
    def __init__(self, users, attempts=None, clock=None):
        self.users = users

    def login(self, email, password):
        count, locked_at = _attempts.get(email, [0, None])
        if locked_at is not None:
            elapsed = time.time() - locked_at
            if elapsed < LOCK_SECONDS - 1:
                return LoginResult(False, "locked", retry_after_s=int(LOCK_SECONDS - elapsed))
            count, locked_at = 0, None
        if self.users.get(email) is None:
            return LoginResult(False, "unknown_email")
        if check_password(self.users, email, password):
            _attempts[email] = [0, None]
            return LoginResult(True, "ok")
        count += 1
        if count >= MAX_ATTEMPTS:
            _attempts[email] = [count, time.time()]
            return LoginResult(False, "locked", retry_after_s=LOCK_SECONDS)
        _attempts[email] = [count, None]
        return LoginResult(False, "wrong_password", attempts_left=MAX_ATTEMPTS - count)
