---
name: principles-failures
description: Write the failure list before building, each failure a gate a run can fail. Use before making or changing anything people will use, and when a fault reaches use.
---

# Failures

In one line: Before you build, write how the work fails its user, each as a gate a run can fail.

The **failure list** is the failure half of the definition of done (`principles-method` owns the whole), written before the work. Each item names what the user would see go wrong and the gate that catches it. A **gate** is a threshold and a method to check it, with a number wherever the property is a quantity. The list lives in the project, next to the work, so every later change runs against it.

Write the list first. Skip it only when an existing gate already covers the change, or the change cannot alter what a person sees, hears, holds, or relies on; name the gate or say which in one line.

## Steps

1. **Name the user and the result.** One sentence: who uses it, and what they must get.
2. **List failures from the user's side.** Write what they would see, hear, or feel go wrong, in their words. Consider every row of the sweep below. Gate a failure only when this change could plausibly cause it for this user; list the rest under Not covered. Each gate costs a check to keep, so a defensive extra is scope, not rigor.
3. **Give each failure a gate.** A number, a threshold, and a method: "first result within 1.5 s of launch, every run, from the saved trace", not "fast". Where the property is a judgment, the gate is a side-by-side comparison with the reference from `principles-reference`, and the difference that fails it.
4. **Mark each gate's kind.** Offline: a command checks it. Live: it needs real hardware, real accounts, or real people. Review: a reviewer who sees only the artifact and the reference judges it.
5. **Add the quiet faults.** These often pass self-checks and still ship:
   - copy that promises what the code does not do;
   - two parts that contradict each other, such as a mark on screen against the message beside it;
   - a label whose control does something else;
   - a check that exits 0 without running;
   - a fix that removes the symptom and leaves the state that caused it.
6. **Wire the offline gates before or with the code.** Put each one into the project's verify command. Watch each fail once on a known-bad case (`principles-verify`).
7. **Build to the list.** When the work reveals a new failure, add it as a gate before fixing it.
8. **Report every gate** as passed, failed, or not run, with its evidence. A stage that did not run is not a pass, whatever it printed.
9. **Fold back.** When a fault reaches use, add it to the list as a dated gate, then fix it (`principles-lessons`). Remove a gate only when its rule goes.

## The sweep

| Where | Failures to look for |
|---|---|
| First use | Empty state, missing permission, cold start, nothing configured yet |
| Main path | The one result is slow, wrong, unclear, or needs a step it should not |
| Worst-case input | Long, empty, one character, huge counts, non-Latin text, invalid values, duplicates |
| Interruption | Quit, cancel, lost connection, device change, a second action during the first |
| Dependencies | A service, worker, file, or part that is slow, gone, or returns nonsense |
| Time | Return after a week, a stale cache, wear, drift, a version change |
| Edges of access | Smallest screen, slowest device, keyboard only, screen reader, reduced motion, sound off, glare, gloves |
| Safety and trust | Data loss, an action the user did not choose, a claim the work cannot keep |

## Format

Save it as `<area>-failures.md`, or where the project keeps its checks.

```
# <Area> failures

Write these checks before <the change>. They run against <the real thing, fixture, or rig>.

- <What the user sees go wrong.> Gate: <number, threshold, method>. Kind: offline | live | review.
- ...

Evidence: <where results are saved>. Not covered: <what this list leaves out, and why>.
```

Gates from different media, for the level of precision:

- Playback reaches audible output within 1.5 s of the first input sample, every run, from the saved trace. Kind: offline.
- At the narrowest and widest supported widths nothing scrolls sideways and no text is under 12 px. Kind: offline.
- After a stop result, nothing on screen marks another option as the next step. Kind: review.
- The confirmation states exactly what happened to the address: sent, stored, or neither. Kind: review.
- The bracket holds 3 times the working load for 10 minutes with permanent set under 0.1 mm. Kind: live.
- A new reader finds the install command within 10 seconds of opening the page. Kind: live, 5 readers.

## Principles

| Principle | Failure | Check |
|---|---|---|
| Gates before code | Done is defined after the build, by what the build happens to do | Is the list dated before the first change to the work? |
| A gate a run can fail | "Fast", "clean", or "works on mobile" passes every version | Could a plausible wrong version fail this gate? |
| The user's side | Gates test internals while the user meets a different fault | Is each item written as what the user would see? |
| Kinds kept apart | An offline pass is reported as proof of live behavior | Does the report list live and review gates on their own lines? |
| Not run is not passed | A stage that never ran reads as green | Does each gate show evidence or the words "not run"? |
| Faults become gates | The same fault returns after the fix | Does each fault that reached use have a dated gate? |

Pairs with: before `principles-verify`, `principles-method`; after `principles-reference`, `principles-lessons`.
