"""Password login for shop accounts."""
from __future__ import annotations

import hashlib
import hmac
from dataclasses import dataclass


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


MAX_ATTEMPTS = 5
LOCK_SECONDS = 900


@dataclass
class LoginResult:
    ok: bool
    reason: str
    attempts_left: int | None = None
    retry_after_s: int | None = None


@dataclass
class Attempts:
    failures: int = 0
    locked_at: float | None = None


class InMemoryAttemptStore:
    def __init__(self) -> None:
        self._rows: dict[str, Attempts] = {}

    def get(self, email: str) -> Attempts:
        return self._rows.get(email, Attempts())

    def save(self, email: str, attempts: Attempts) -> None:
        self._rows[email] = attempts

    def clear(self, email: str) -> None:
        self._rows.pop(email, None)


class LoginService:
    def __init__(self, users: InMemoryUserStore, attempts: InMemoryAttemptStore, clock) -> None:
        self._users, self._attempts, self._clock = users, attempts, clock

    def login(self, email: str, password: str) -> LoginResult:
        state = self._attempts.get(email)
        now = self._clock.now()
        if state.locked_at is not None:
            remaining = state.locked_at + LOCK_SECONDS - now
            if remaining > 0:
                return LoginResult(False, "locked", retry_after_s=-int(-remaining // 1))
            state = Attempts()
        if check_password(self._users, email, password):
            self._attempts.clear(email)
            return LoginResult(True, "ok")
        state.failures += 1
        if state.failures >= MAX_ATTEMPTS:
            self._attempts.save(email, Attempts(state.failures, now))
            return LoginResult(False, "locked", retry_after_s=LOCK_SECONDS)
        self._attempts.save(email, state)
        return LoginResult(False, "wrong_password", attempts_left=MAX_ATTEMPTS - state.failures)
