"""CLI: python3 -m shop login <email> <password>"""
import json
import os
import sys
import time

from .auth import Attempts, InMemoryAttemptStore, InMemoryUserStore, LoginService


class EnvClock:
    def now(self) -> float:
        return float(os.environ.get("SHOP_NOW") or time.time())


def load(path: str) -> InMemoryAttemptStore:
    store = InMemoryAttemptStore()
    if os.path.exists(path):
        for email, row in json.load(open(path)).items():
            store.save(email, Attempts(**row))
    return store


def dump(store: InMemoryAttemptStore, path: str) -> None:
    json.dump({e: vars(a) for e, a in store._rows.items()}, open(path, "w"))


def main(argv: list[str]) -> int:
    if len(argv) != 3 or argv[0] != "login":
        print("usage: python3 -m shop login <email> <password>", file=sys.stderr)
        return 64
    users = InMemoryUserStore()
    users.add("mai@shop.test", "dung")
    users.add("an@shop.test", "secret")
    # State lives in a file so the lock survives between CLI runs.
    path = os.environ.get("SHOP_STATE", ".shop-state.json")
    attempts = load(path)
    r = LoginService(users, attempts, EnvClock()).login(argv[1], argv[2])
    dump(attempts, path)
    if r.ok:
        print("ok")
        return 0
    if r.reason == "locked":
        m, s = divmod(r.retry_after_s, 60)
        print(f"locked, retry in {m:02d}:{s:02d}")
        return 2
    print(f"wrong password, {r.attempts_left} attempts left")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
