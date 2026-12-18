# Interactive HTML review map

Build it for a module, feature or whole-project review. For a diff or one small unit, build it only when the user asks. The map shows the deep checks so the reader can verify them. A finding list alone is not enough.

## The deep checks

Do every check that applies.

| View (data key) | The check | Complete means |
|---|---|---|
| Architecture (`graph`) | the parts, how data moves, which connections are wrong | callers, in-scope components, stores and external systems. Every connection judged ok, deviates, wrong or missing |
| Flows (`flows`) | how the critical paths run, step by step | one per critical path, usually 2 to 4, such as authorization, the main write and the main inbound event. Standard and current side by side |
| Code graph (`code`) | who depends on whom, against the layer rules | every class or module in scope with file, size and dependencies, plus the allowed layer directions |
| Entry points (`endpoints`) | whether each way in has the same guard | **every** route, RPC, consumer, job and tool, each read in its handler |
| Standard (`compare`) | differences from the standard, topic by topic | every applicable section, including what conforms |
| Conventions (`conventions`) | which written rules hold, with numbers | each rule with `file:line`, long methods (`hotspots`), documentation debt (`docDebt`), clean-up order (`roadmap`) |
| Files to fix (`files`, `ratio`) | how much of the code breaks the standard | every source file checked against each rule. See below |

`ratio` is the number of files with a violation divided by the number of files that exist, also per rule and per area. State what the denominator is. Show a structure-only tier beside the total, since one style rule can push the total to 100%.

- A view that does not apply or could not be done gets one line in `skipped` saying why. Lack of time is rarely a reason to skip a mechanical inventory.
- Mark a rule, topic or entry point you did not check as `na` or "not read". Never leave the row out or mark it `ok`.

## Layers come from the folder, not the file name

A file belongs to the folder it sits in. If its content belongs to another layer, such as routes inside `Application`, keep it in its real column and set `misplaced`. Show a required layer that the repo lacks as an empty column that says so.

## Generate the inventories

Collect classes, dependencies, sizes, long methods, missing docs and routes with search or a throwaway script in a scratch folder. Let the script write that part of the data.

- Spot-check a few rows against the source.
- Say in `conventions.desc` how you got the numbers and how approximate they are. Text matching is not a compiler.
- Statuses, guard types and findings come from reading, not from the script.

## Build the file

`assets/review-map.html` is a static page that renders `window.REVIEW_DATA`, with no build step or network. Ship **one self-contained `.html` file**.

1. Copy `assets/review-map.html` to the output folder under the name you want to ship.
2. Replace the marker line `/*REVIEW_DATA_HERE*/`, which appears once near the end, with `window.REVIEW_DATA = { ... };`. `assets/review-data.js` holds the schema in its header comment and a filled sample. Read it, but do not copy its contents.
3. Link findings to the pictures with `nodes`, `edges`, `classes`, `endpoints.rows[].finding` and the `flows` step `id`.
4. Leave the rest of the HTML alone unless the scope needs a view it does not have.
5. Write in the user's language. `labels` translates the page's own words.

Colours have fixed meanings:

- red: critical or wrong
- orange: high or deviating
- yellow: medium or weak
- blue: low
- green: conforming or worth keeping
- grey: not checked

## Check it

Every box, edge and row comes from code you read or searched. Mark anything inferred. Ids and counts match the report.

A syntax error in the data blanks the whole page, and a wrong id drops a marker without an error. Open the page, look at each tab and click one node. Use headless-browser screenshots if available. If you could not view it, say so in the hand-over.
