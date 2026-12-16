---
name: plan-big-request
description: Turns a request that is too large or too vague to build in one step into a map the user can see and come back to, with the destination in one line, what is out of scope, the slices in order with the biggest unknown first, and the open decisions and unknowns with who decides each one and what will clear each one. Also reopens an existing map to settle one open decision and update the map. Use when a request spans several features, or when nobody can yet say what done looks like. A small, clear request gets no map.
disable-model-invocation: true
---

# Plan a big request

When a request is too large or too vague, an agent tends either to start building at once, or to write a confident plan about things nobody knows yet. This skill does neither. It produces a map that shows where the work is going, which slice to build first, and which decisions are still open. The map holds decisions, not the product: write no code, no tickets and no acceptance criteria.

Answer the user in their language, and write the map in their language too. The English headings in the template below are placeholders.

The skill runs in one of two ways. When there is no map yet, it draws one. When the user points to an existing map, it settles one open decision or unknown and updates the map, as described in "Come back to a map".

## Decide whether the request needs a map

Read the repo first: what already exists, and what each part of the request would touch. Never ask the user something the repo answers. Also read `.claude/cunk/storage.md` and anything else in `.claude/cunk/` about plans. Where those files differ from this skill, follow them.

A request needs no map when it has one outcome that a person can use, you can say what done looks like, and it fits in one slice. In that case, say in one line that no map is needed and why, say that the request can go straight to the acceptance step, and stop. Write no file, and do not design or slice the request.

## Settle the destination when the request is vague

The destination is what will be true when the work is finished, stated in one line. A request is vague when you cannot write that line, because nobody has said who the work is for, what is wrong today, or what better would look like. Do not draw slices for a vague request. Read `../core-interview/SKILL.md` and follow it to ask the questions that settle the destination and the out-of-scope list, with options drawn from what the repo shows. Ask nothing else in these rounds. Every other question goes on the map as an open decision.

A request that names its parts, such as features, systems or screens, is large but not vague, even when much about it is unknown. Draw its map now. If the destination still needs the user's confirmation, propose one on the map and ask about it there.

## Draw the map

Write one file, `.cunk/<short-name>-map.md`. It is scratch and is never committed. Use this shape:

```markdown
# <the request in a few words>

## Destination
<what is true when the work is finished, in one line>

## Out of scope
- <what this work will not do>: <why>

## Slices
1. <name>: <what a person can do after this slice>. Touches: <the parts of the code or system it changes>. Tests: <the unknown it tests, if any>. Waits on: <open decisions or unknowns, or "nothing">.
2. ...

## Open decisions
- <question>. Decides: <person or role>. Recommend: <option and reason, or "no basis">. Blocks: <slice>.

## Unknowns
- <what nobody knows yet>. Cleared by: <what would produce the answer, such as a throwaway experiment, a measurement, a question to another team, or reading a document>. Blocks: <slice>.

## Settled
- <decision or unknown>: <answer>. Decided by: <who>.
```

The "Settled" section is empty when you first draw the map.

### Destination and out of scope

The destination describes a result, not a list of work. The out-of-scope list names what someone could reasonably expect this work to include but that it will not do. Every slice, open decision and unknown must serve the destination, and anything that does not serve it goes on the out-of-scope list. These two parts stop the map from growing without end. An item on the out-of-scope list comes back only if the user changes the destination.

### Slices

- Each slice is usable and acceptable by itself: after it, a person can do something they could not do before, and someone can check that it works. A layer, such as "the database tables" or "the API", is not a slice. "A shop owner creates one fixed-amount coupon and a customer uses it at checkout" is a slice. A slice that cannot be accepted alone joins its neighbour.
- Order the slices so that the biggest unknown is tested first. The biggest unknown is the one whose answer would change the most of the map if it went badly. Make slice 1 the thinnest path that a person can use from start to finish and that runs through that unknown, so that later slices add to something that already works.
- Make slice 1 small enough to go to the acceptance step once the decisions it waits on are settled. Later slices can stay coarse, because settling decisions will change them.

### Open decisions and unknowns

- An open decision is a question that someone could answer today by choosing. An unknown is a question that nobody can answer yet, because the facts it needs do not exist yet. When you are unsure which one a question is, ask whether a person could answer it now if you put it to them.
- Every open decision names who decides it: the user, or another person or role that the user names. You never decide it. If you cannot tell who decides it, write "owner unknown" and ask the user. Recommend an option only where the repo or the request gives a reason, and otherwise write "no basis".
- Every unknown names what will clear it. Do not split an unknown into smaller pieces, because once it is cleared it may turn into several decisions or into none.
- A question the repo answers is neither. Look the answer up and write it where it applies.

## Show the map

Show the map in chat. Say which slice to build first, and which open decisions and unknowns must be settled before that slice can go to the acceptance step. Then ask whether to keep the file and where. If `.claude/cunk/storage.md` names a place for plans, propose that place. If there is no storage.md, ask. Write to the kept place only after the user approves. Until then, the file stays scratch under `.cunk/`.

Then stop. Do not settle the open decisions in the same run unless the user asks you to. Each later run settles them one at a time.

## Come back to a map

The user runs the skill again and gives the map, and may name the open decision or unknown to work on. Settle only one open decision or unknown per run, because each answer can change the rest of the map. Below, "the item" means that one open decision or unknown.

1. Read the map, and read what has changed in the repo since the map was last updated. Mark each slice that has been built and accepted as done.
2. Pick the item. Take the one the user names. If the user names none, take the one that the first unfinished slice waits on.
3. Settle the item.
   - If the user decides it, ask the user by following `../core-interview/SKILL.md`.
   - If another person decides it, do not answer for them. Write the question for that person, with the options and your recommendation, and record the answer when the user brings it back.
   - If it is an unknown, clear it yourself when reading is enough, for example the repo, a library's source or its documentation. If clearing it needs an experiment or a prototype that runs, say what to run and which result would lead to which choice, and leave the run to the user. This skill writes no code.
4. Update the map. Move the item to "Settled" with the answer and who decided it. Then change whatever the answer affects: add the new decisions it raises, turn unknowns that are now clear into open decisions, merge, split or reorder slices, and move anything that now lies beyond the destination to the out-of-scope list. If the answer changes the destination itself, stop and ask the user before you change it, and say what the change does to the out-of-scope list.
5. Tell the user in a few lines what changed on the map and which item comes next. If the map is kept outside `.cunk/`, show the changes and write them there only after the user approves. Never commit the map.

When no open decision or unknown blocks any slice, tell the user that the way to the destination is clear and that the map is finished. From then on, the next step is to build the slices, which this skill does not do.
