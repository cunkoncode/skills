const crypto = require("crypto");
const db = require("./db");

// Partners send X-Api-Key; we store only its SHA-256.
// req.partner = { id, customerIds } for every partner call.
async function requirePartner(req, res, next) {
  const key = req.get("x-api-key");
  if (!key) return res.status(401).end();
  const hash = crypto.createHash("sha256").update(key).digest("hex");
  const partner = await db.partners.findByKeyHash(hash);
  if (!partner) return res.status(401).end();
  req.partner = partner;
  next();
}
module.exports = { requirePartner };
