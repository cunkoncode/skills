# depot

Keeps track of the parcels in a pick-up point: what came in, on which shelf it is, who collected it and what they paid.
Three pick-up points run it, each on its own machine, since 2024.

- `depotd` is the service. It serves the HTTP API and runs the jobs in `config/jobs.json`.
- `depotctl` is for the people on site: `depotctl list`, `depotctl export`.
- `ops/` holds what cron runs on each machine.
- `web/` is the page on the scanner at the counter.
