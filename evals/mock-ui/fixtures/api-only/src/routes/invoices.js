const router = require("express").Router();
const db = require("../db");

router.get("/:id", async (req, res) => {
  const inv = await db.invoices.find(req.params.id);
  if (!inv) return res.status(404).end();
  res.json(inv);
});

router.get("/", async (req, res) => {
  res.json(await db.invoices.list({ customerId: req.query.customer_id }));
});

router.post("/", async (req, res) => {
  res.status(201).json(await db.invoices.create({ ...req.body, status: "open" }));
});

router.post("/:id/void", async (req, res) => {
  const inv = await db.invoices.update(req.params.id, { status: "void" });
  if (!inv) return res.status(404).end();
  res.json(inv);
});

module.exports = router;
