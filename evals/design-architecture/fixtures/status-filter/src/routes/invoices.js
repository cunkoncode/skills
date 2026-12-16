const router = require("express").Router();
const { requirePartner } = require("../auth");
const db = require("../db");

// Partner reads: only invoices of the partner's own customers.
router.get("/:id", requirePartner, async (req, res) => {
  const inv = await db.invoices.find(req.params.id);
  if (!inv || !req.partner.customerIds.includes(inv.customerId)) return res.status(404).end();
  res.json(inv);
});

router.get("/", requirePartner, async (req, res) => {
  const customerId = req.query.customer_id;
  if (!customerId) return res.status(400).json({ error: "customer_id is required" });
  if (!req.partner.customerIds.includes(customerId)) return res.json([]);
  res.json(await db.invoices.list({ customerId }));
});

// Internal only (orders service, private network).
router.post("/", async (req, res) => {
  res.status(201).json(await db.invoices.create({ ...req.body, status: "open" }));
});

router.post("/:id/void", async (req, res) => {
  const inv = await db.invoices.update(req.params.id, { status: "void" });
  if (!inv) return res.status(404).end();
  res.json(inv);
});

module.exports = router;
