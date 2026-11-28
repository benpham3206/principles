### Make something people will use

For new or changed behavior, a screen, a page, a part, or a piece of writing someone will use or judge.

1. Name the person it serves and the one result they will notice.
2. Write `reference.md` with `principles-reference`: the best real work at each property the result will be judged on, captured and measured. Write the default you would make without it.
3. Write `failures.md` with `principles-failures` before the first edit. Wire each offline gate into the verify command and watch it fail once.
4. Name the shape and the interfaces it crosses: the data and its states for code, the load path for a part, the argument for prose. For a choice costly to reverse, compare two or three approaches first (`principles-design`).
5. Remove what the change makes unnecessary before you add (`principles-simplify`). Add nothing the request does not need: no extra option, guard, or column.
6. Build the smallest complete version in units that each end in a passing gate. Follow the medium skill for each surface.
7. Put the result beside the reference at the same size, under the same conditions. Fix the largest unexplained difference first: structure, then hierarchy, then motion or timing, then detail.
8. Get a blind review with `review.md`. Fix each finding or say why it stands.
9. Run every gate on the real surface. Report each as passed, failed, or not run.

Surface gates, dated 2026. Add them to `failures.md` when the surface applies:

- **Apple app.** Snapshot light and dark, and the largest Dynamic Type size. Controls at least 44 by 44 pt. Text contrast at least 4.5:1, 3:1 for large text and control edges. Reduce Motion and Increase Contrast honored. Accessibility labels unchanged unless the brief changes them. Never install over or launch the owner's installed app.
- **Web.** Narrowest supported width (390 px) and a desktop width (1280 px): no sideways scroll, no text under 12 px, a visible focus ring on every control, every action reachable by keyboard. Contrast as above. `prefers-reduced-motion` honored. No request the brief did not allow.
- **Every surface.** The first screen does not match the default written in `reference.md`. Copy states only what the code does: a form that sends nothing says so.

**Reply:** the goal and result in one line; what changed for the person who uses it; the reference and the one difference that remains; the gate table; the reviewer's top finding and what you did; what is not done and who must do it.
