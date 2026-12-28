const BASE = "/api";

export async function get(path: string): Promise<any> {
  const r = await fetch(BASE + path, {
    headers: { Authorization: "Bearer " + localStorage.getItem("token") },
  });
  return r.json();
}

export async function post(path: string, body: any): Promise<any> {
  const r = await fetch(BASE + path, {
    method: "POST",
    headers: { Authorization: "Bearer " + localStorage.getItem("token") },
    body: JSON.stringify(body),
  });
  return r.json();
}
