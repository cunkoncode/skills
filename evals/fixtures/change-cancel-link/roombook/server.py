"""JSON API: python3 -m roombook.server --port 8080 --db roombook.db"""
import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from roombook import auth, bookings, config, mail
from roombook.db import connect


def booking_json(row):
    return {
        "id": row["id"],
        "room_id": row["room_id"],
        "starts_at": row["starts_at"],
        "ends_at": row["ends_at"],
        "title": row["title"],
    }


class Handler(BaseHTTPRequestHandler):
    db = None

    def log_message(self, *args):
        pass

    def reply(self, status, body):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def body(self):
        return json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or "{}")

    def user(self):
        return auth.user_for(self.db, self.headers.get("Authorization", "").removeprefix("Bearer "))

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/cancel":
            booking_id = parse_qs(url.query)["booking"][0]
            self.db.execute(f"update bookings set cancelled = 1 where id = {booking_id}")
            self.db.commit()
            return self.reply(200, {"cancelled": True})
        if self.user() is None:
            return self.reply(401, {"error": "log in first"})
        if url.path == "/rooms":
            rows = self.db.execute("select * from rooms order by name").fetchall()
            return self.reply(200, [dict(r) for r in rows])
        if url.path == "/bookings":
            q = parse_qs(url.query)
            rows = bookings.for_day(self.db, int(q["room"][0]), q["day"][0])
            return self.reply(200, [booking_json(r) for r in rows])
        self.reply(404, {"error": "not found"})

    def do_POST(self):
        if self.path == "/login":
            data = self.body()
            token = auth.login(self.db, data["email"], data["password"])
            return self.reply(200, {"token": token}) if token else self.reply(401, {"error": "wrong email or password"})
        user = self.user()
        if user is None:
            return self.reply(401, {"error": "log in first"})
        if self.path == "/bookings":
            data = self.body()
            try:
                booking_id = bookings.book(
                    self.db, user["id"], data["room_id"], data["starts_at"], data["ends_at"], data["title"]
                )
            except bookings.Overlap as e:
                return self.reply(409, {"error": str(e)})
            except bookings.BookingError as e:
                return self.reply(400, {"error": str(e)})
            mail.send(user["email"], "Room booked", f"{data['title']}: {data['starts_at']} to {data['ends_at']}\nCancel: {config.BASE_URL}/cancel?booking={booking_id}")
            return self.reply(201, {"id": booking_id})
        self.reply(404, {"error": "not found"})

    def do_DELETE(self):
        user = self.user()
        if user is None:
            return self.reply(401, {"error": "log in first"})
        if self.path.startswith("/bookings/"):
            try:
                bookings.cancel(self.db, int(self.path.rsplit("/", 1)[1]), user)
            except bookings.NotAllowed as e:
                return self.reply(403, {"error": str(e)})
            except bookings.BookingError as e:
                return self.reply(404, {"error": str(e)})
            return self.reply(200, {"cancelled": True})
        self.reply(404, {"error": "not found"})


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--port", type=int, default=8080)
    p.add_argument("--db", default="roombook.db")
    args = p.parse_args()
    Handler.db = connect(args.db)
    ThreadingHTTPServer(("127.0.0.1", args.port), Handler).serve_forever()


if __name__ == "__main__":
    main()
