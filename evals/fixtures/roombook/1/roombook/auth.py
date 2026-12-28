import hashlib
import hmac
import secrets

TOKENS = {}


def hash_password(password, salt=None):
    salt = salt or secrets.token_hex(8)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 50_000).hex()
    return f"{salt}${digest}"


def login(db, email, password):
    user = db.execute("select * from users where email = ?", (email,)).fetchone()
    if user is None:
        return None
    salt = user["password"].split("$")[0]
    if not hmac.compare_digest(hash_password(password, salt), user["password"]):
        return None
    token = secrets.token_urlsafe(24)
    TOKENS[token] = user["id"]
    return token


def user_for(db, token):
    user_id = TOKENS.get(token)
    if user_id is None:
        return None
    return db.execute("select * from users where id = ?", (user_id,)).fetchone()
