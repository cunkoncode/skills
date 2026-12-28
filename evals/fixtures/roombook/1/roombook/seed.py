"""Fill a database with sample data: python3 -m roombook.seed roombook.db"""
import sys

from roombook.auth import hash_password
from roombook.db import connect


def fill(db):
    db.executemany(
        "insert into users(id, name, email, password, is_admin) values (?, ?, ?, ?, ?)",
        [
            (1, "Ana", "ana@example.com", hash_password("ana-pass"), 0),
            (2, "Binh", "binh@example.com", hash_password("binh-pass"), 0),
            (3, "Chi", "chi@example.com", hash_password("chi-pass"), 1),
        ],
    )
    db.executemany("insert into rooms(id, name, seats) values (?, ?, ?)", [(1, "Lan", 4), (2, "Sen", 8), (3, "Hall", 60)])
    db.commit()


if __name__ == "__main__":
    fill(connect(sys.argv[1]))
