// In-memory store; production uses Postgres via the same interface.
// Invoice status: open -> paid (on charge) | void.
const rows = { invoices: new Map(), charges: new Map() };
let seq = 0;
const table = (name) => ({
  find: async (id) => rows[name].get(id),
  list: async (f) => [...rows[name].values()].filter((r) => !f.customerId || r.customerId === f.customerId),
  create: async (r) => { const id = String(++seq); rows[name].set(id, { id, ...r }); return { id, ...r }; },
  update: async (id, patch) => { const r = rows[name].get(id); if (!r) return null; Object.assign(r, patch); return r; },
});
const partners = new Map(); // keyHash -> { id, customerIds }
module.exports = {
  invoices: table("invoices"),
  charges: table("charges"),
  partners: { findByKeyHash: async (h) => partners.get(h) || null },
};
