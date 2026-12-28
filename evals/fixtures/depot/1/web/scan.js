// The page on the scanner at the counter.
const labels = { received: "Not on a shelf yet", shelved: "Ready", held: "Do not hand out", collected: "Gone", returned: "Gone" };

async function show(code) {
  const r = await fetch(`/parcels/${encodeURIComponent(code)}`, { headers: { Authorization: `Bearer ${localStorage.token}` } });
  const p = await r.json();
  document.querySelector("#state").textContent = r.ok ? labels[p.status] : p.error;
  document.querySelector("#who").textContent = r.ok ? p.customer : "";
  document.querySelector("#hand-out").disabled = !r.ok || p.status !== "shelved";
}

document.querySelector("form").addEventListener("submit", (e) => {
  e.preventDefault();
  show(e.target.code.value.trim());
});
