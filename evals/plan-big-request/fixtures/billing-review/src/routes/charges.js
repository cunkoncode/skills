const router = require("express").Router();
const db = require("../db");

router.post("/", async (req, res) => {
  const { invoiceId, amount, currency } = req.body;
  res.status(201).json(await db.charges.create({ invoiceId, amount, currency }));
});

module.exports = router;
