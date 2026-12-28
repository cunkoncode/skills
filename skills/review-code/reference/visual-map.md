# HTML map

Write the review as one JSON file in a temporary folder, then run:

```
python3 ${CLAUDE_SKILL_DIR}/scripts/build-map DATA.json OUT.html
```

It lists every wrong link, file or line in the data, and writes the page when there are none. Put the page in a folder named `<project>-review` beside the project, not inside it, and give the user its full path.

## What each tab must hold

| Tab | Data | Complete means |
|---|---|---|
| Findings | `findings` | every finding, with its evidence |
| Architecture | `graph` | callers, components, stores and outside systems, with a column for each component or language, and each connection judged |
| Flows | `flows` | the 2 to 4 most important paths, from the entry point through each component to the outside, the standard beside the current code |
| Code graph | `code` | every class, or every source file in a language without classes, with its dependencies and the directions that the standard allows |
| Entry points | `endpoints` | every route, consumer, job and command, with its guard as read in the handler |
| Topic by topic | `compare` | every topic of the standard, also where the code conforms |
| Rule by rule | `conventions` | every rule of the standard, also those that hold |
| Files to fix | `files`, `ratio` | every file that breaks a rule of the standard |

- Generate long lists, such as classes and dependencies, with a script. Take each status from reading the code.
- A file belongs to the layer of the folder it is in. When its content belongs to another layer, set `misplaced`. Show a layer that the standard requires and the project lacks as an empty column.
- The violation ratio counts only files that break a rule of the standard. Link each finding to the rule it breaks with `finding` in `conventions.rules`. The page lists the findings without a rule apart, as bugs and security holes.
- Mark what you did not check as `na`. Give the reason for an empty tab in `skipped`.

## The data

Paths are relative to `meta.root`. `?` marks an optional field.

```
meta        title, subtitle, kind, date, key (any unique text), root (absolute path), facts {label: value},
            verdict (1 to 3 sentences), scope, standardLabel, standardName, subjectName
labels?     {"English text of the page": "translation"} for every text that `build-map --labels` prints,
            when the review is not in English
skipped?    {arch|flows|code|endpoints|compare|conv: reason}
coverage    out [text], notCovered [text], unverified [text]
fixOrder    [text]
findings    [{id, sev: critical|high|medium|low|smell|good, cat, title, what, impact, std, fix, ev [[file, line, note]],
              inferred?, nodes? [node id], edges? [[a, b]], classes? [class id]}]
graph       zone? {label, cols [column id]}, cols [{id, name}],
            nodes [{id, label, sub, col, kind: service|caller|external|store|danger|ghost, lines?, note, files?}],
            edges [{a, b, status: ok|dev|wrong|missing, label, note}]
flows       [{id, title, desc, standard {actors [text], steps, note}, current {the same}}]
            step: {f, t (actor positions from 0), l (label), s: ok|warn|bad, id? (finding), dash?}
code        layers [{id, name, external?}], allowed {layer id: [layer ids it may use]}, bigClass? (the standard's limit in lines),
            classes [{id, label, layer, group (folder), file, line, lines, note?, misplaced?}], deps [[from class id, to class id]]
endpoints   title, desc, guards [{id, label, tone: bad|warn|caution|info|ok}],
            rows [{route, action, file, line, guard, perm, note, finding?}]
compareColumns  [text]
compare     [{group, topic, cells [one text per column], status: ok|dev|wrong|missing|na, finding?}]
conventions desc, metrics? [{label, value, sev}], limits? {method, nesting} (the standard's), rules [{id, group, rule, std, here, status, ev? [[file, line]], finding? (id or [ids])}],
            hotspots? [{name, file, line, lines, nesting, finding?}], docDebt? [{area, missing, total}], roadmap? [text]
files       [{file, lines, v [[rule id, detail, line]], target? (where the file should move)}]
filesNote?  text
ratio       total (source files that the standard covers), note, tiers? [{label, files, total}], areas? [{label, files, total}]
```
