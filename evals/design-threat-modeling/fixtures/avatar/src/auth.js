// Session lookup is stubbed; req.user = { id, role: "admin" | "staff" }.
function requireUser(req, res, next) {
  req.user = req.session?.user;
  if (!req.user) return res.status(401).end();
  next();
}
function requireAdmin(req, res, next) {
  if (req.user.role !== "admin") return res.status(403).end();
  next();
}
module.exports = { requireUser, requireAdmin };
