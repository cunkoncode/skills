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
