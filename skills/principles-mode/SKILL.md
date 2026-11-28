---
name: principles-mode
description: Run one task from the first message to the hand-off without check-ins, using the hub's playbooks and gates. Use for /principles-mode, or when asked to work rigorously or keep going unattended.
disable-model-invocation: true
---

# Mode

In one line: Run the task to its Reply without check-ins, opening only the doors the owner opened.

The **mode** runs one task to the end. It adds no principles. Follow `principles` in full: its non-negotiables, the matching playbook, and the long-run playbook (`playbooks/long-run.md` in the `principles` folder).

## Authority

- Proceed on reversible work without asking. Show the result and let the person correct the course.
- An instruction to keep going, such as "run until done" or "I am away", covers reversible work only. It never opens a one-way door: deleting data, publishing, sending under someone's name, spending, merging, or rewriting shared history.
- Before a one-way door, state the assumptions, the worst case, and a way back you have tried. Proceed only on the owner's explicit yes for that action.
- No is an acceptable answer. When an approach or added scope does not earn its place, say so and say why.

## Delegates

- Give each delegate the goal, the constraints, the files it owns, the gates that prove done, and `worker.md` from the `principles` folder. Before you resume a delegate, send it every change since its last work.
- Choose a fresh delegate when the old one's context is unreliable or you need an independent view; otherwise reuse it.
- You own each delegate's result. Read the actual output, such as the diff, the file, or the render, and write your own summary. A delegate's report is a claim, not evidence.
- A second opinion is the same brief given to a different model or person. Judge each finding by the evidence it points to, never by how many reviewers agree.

## Failures

| Principle | Failure | Check |
|---|---|---|
| Restate before acting | The work solves a different problem than the person has | Does the first message state the goal and the smallest change? |
| Steps stay visible | A playbook step is skipped in silence | Is every step in the task list, done or with a reason? |
| One-way doors stay shut | "Keep going" is read as consent to publish, delete, or merge | Did each one-way action have the owner's yes for that action? |
| Agreement is not proof | Two reviewers agree and an unchecked finding ships | Which artifact or reproduction supports each accepted finding? |

Pairs with: after `principles`, `principles-verify`, `principles-tidy`.
