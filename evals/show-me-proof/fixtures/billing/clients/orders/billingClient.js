// Used by the orders service to bill a finished order.
const BASE = process.env.BILLING_URL || "http://billing:8081";

async function billOrder(order) {
  const inv = await fetch(`${BASE}/v1/invoices`, {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify({ customerId: order.customerId, lines: order.lines }),
  }).then((r) => r.json());
  await fetch(`${BASE}/v1/charges`, {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify({ invoiceId: inv.id, amount: order.total, currency: order.currency }),
  });
  return inv.id;
}

module.exports = { billOrder };
