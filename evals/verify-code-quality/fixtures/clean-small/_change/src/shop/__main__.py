"""CLI: python3 -m shop login <email> <password>"""
import sys

from .auth import InMemoryUserStore, check_password


def main(argv: list[str]) -> int:
    users = InMemoryUserStore()
    users.add("mai@shop.test", "dung")
    if len(argv) != 3 or argv[0] != "login":
        print("usage: python3 -m shop login <email> <password>", file=sys.stderr)
        return 64
    if check_password(users, argv[1], argv[2]):
        print("ok")
        return 0
    print("wrong password")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
