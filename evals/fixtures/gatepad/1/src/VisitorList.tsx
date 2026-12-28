import { useEffect, useState } from "react";
import { get, post } from "./api";

export function VisitorList() {
  const [name, setName] = useState("");
  const [visitors, setVisitors] = useState<any[]>([]);

  useEffect(() => {
    get("/visitors?name=" + name).then(setVisitors);
  }, [name]);

  useEffect(() => {
    setInterval(() => get("/visitors?name=" + name).then(setVisitors), 10000);
  }, []);

  function checkIn(id: number) {
    post("/visitors/" + id + "/check-in", {});
    setVisitors(visitors.map((v) => (v.id === id ? { ...v, in: true } : v)));
  }

  return (
    <div>
      <input value={name} onChange={(e) => setName(e.target.value)} />
      {visitors.map((v) => (
        <div key={v.id} onClick={() => checkIn(v.id)}>
          {v.name} {v.company} {v.in ? "in" : ""}
        </div>
      ))}
    </div>
  );
}
