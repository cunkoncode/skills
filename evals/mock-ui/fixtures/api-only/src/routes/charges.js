const router = require("express").Router();
const db = require("../db");

router.post("/", async (req, res) => {
  const { invoiceId, amount, currency } = req.body;
  const charge = await db.charges.create({ invoiceId, amount, currency });
  await db.invoices.update(invoiceId, { status: "paid" });
  res.status(201).json(charge);
});

module.exports = router;
