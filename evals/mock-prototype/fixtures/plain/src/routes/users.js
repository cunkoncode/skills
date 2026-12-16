const router = require("express").Router();
const { requireAdmin } = require("../auth");
const db = require("../db");

// List users, filtered by ?status=active|suspended|invited
router.get("/", requireAdmin, async (req, res) => {
  res.json(await db.users.list({ status: req.query.status }));
});

module.exports = router;
