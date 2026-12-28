import sqlite3

SCHEMA = """
create table if not exists users(
  id integer primary key,
  name text not null,
  email text not null unique,
  password text not null,
  is_admin integer not null default 0
);
create table if not exists rooms(
  id integer primary key,
  name text not null unique,
  seats integer not null
);
create table if not exists bookings(
  id integer primary key,
  room_id integer not null references rooms(id),
  user_id integer not null references users(id),
  starts_at text not null,
  ends_at text not null,
  title text not null,
  cancelled integer not null default 0,
  note text not null default ''
);
"""


def connect(path):
    db = sqlite3.connect(path, check_same_thread=False)
    db.row_factory = sqlite3.Row
    db.executescript(SCHEMA)
    if "note" not in [c["name"] for c in db.execute("pragma table_info(bookings)")]:
        db.execute("alter table bookings add column note text not null default ''")
    return db
