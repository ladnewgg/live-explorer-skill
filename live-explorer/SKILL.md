---
name: live-explorer
description: Give a team of agents access to one live system (a real web app in a logged-in browser, a phone, a test account, a staging server) through a single explorer agent and a queue of questions, so that builders get measured facts without ever touching it. Use when agents rebuild, clone, integrate with or test against an existing app and may need to check how the original really behaves, when several agents would otherwise share one browser or device, or when the user says "explorateur", "file de questions", "un seul agent sur le navigateur", "aller voir sur le vrai site", "live explorer". Also use when you are launched as the explorer, or to answer or triage questions already in the queue. Not for a one-off look at a page by a single agent, nor for general web research.
---

# Live explorer

Builders often lack one fact about the original system. If each of them opens it, they spoil each other's measurements, leave it modified, and multiply the risks for the account. If nobody can, they guess. So one agent, the **explorer**, owns the live system, and everyone else asks it questions through files.

Answer the user in their language. Files follow the project's language, except the field names of a question, which the script reads.

## Which part to do

- **The project has no queue yet**: Set up.
- **You are the main session**: Dispatch.
- **You build and lack a fact**: Ask.
- **You were launched as the explorer**: read `references/explorer.md` and follow it.

## Set up

1. Agree with the user on what the explorer may do on the live system, and on which account. Prefer a dedicated test account. This skill grants nothing by itself.
2. Create the queue folder (default `docs/live-queue/`) and in it `EXPLORER.md`, from `references/explorer-notes-template.md`: access, limits, tools, how to save and compare the state, known traps.
3. Put the Ask section below in the brief of every builder and manager, with the queue path. An agent that was not told about the queue will guess in silence.
4. Prove the round trip with one real question, from a builder to the answer in its hands, before relying on it.

## Ask

1. Search what was already collected first: captures, analysis, specification, answered questions.
2. Ask only if the answer changes what you build. Group similar points in one question.
3. Create the file: `python3 <skill>/scripts/queue.py new <folder> <subject> [--blocking]`, then fill in the question and your provisional behaviour. Say what to measure and on which element, not only what you wonder.
4. Send the path up at once with SendMessage (worker, manager, lead, then `main`). The file survives a cut, and the message avoids waiting for the next check.
5. Do not wait. Go on with the provisional behaviour, isolated in one place so that it is cheap to change, or take another task.
6. In your delivery report, list each provisional behaviour that remains. Choosing one without asking is a gap for the review to catch when the answer would have changed the work.

Before starting a package, its manager lists the points the specification leaves open and sends in one go those that matter. Questions asked early cost no rework.

## Dispatch

The main session alone launches or wakes the explorer. That makes it the lock: never two explorers, and never during another use of the same system.

- **On a question**: launch the explorer in the background, model named (Opus is enough), or wake it with SendMessage if it exists. Do this even while a phase lead is working. Its brief: the queue folder, `references/explorer.md`, the project's rules, the user's authorisations copied in full.
- **On an answer**: pass it to the asker's lead at once. If it contradicts a frozen contract, the lead decides. The explorer never edits the specification.
- **At each loop pass**: run `python3 <skill>/scripts/queue.py list <folder>`. It prints open questions in priority order. This is the safety net, not the normal path.
- **Queue empty**: the explorer may fill known gaps in the coverage, if the user wants it. Say so in its brief and name the list, otherwise it simply stops. This spends quota and keeps the system busy.

Priority: blocking question, ordinary question, coverage.
