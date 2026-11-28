### Restructure without changing behavior

For a rename, extraction, merge, move, or new internal shape.

1. Name the burden the change removes: two sources of truth, a dependency, a rule that must change in several places.
2. Pin current behavior with checks on what users observe, not on internals. Watch them pass before you start.
3. Delete dead parts before adding the new shape.
4. Move in small steps. Run the pin after each one.
5. Move every caller to the new path and remove the old path in the same change, unless stored data or outside callers need a staged migration (`principles-code`).
6. Keep the change only if the named burden shrank. Otherwise revert it.

**Reply:** the burden removed and how you measured it; the pin and its result before and after; what was deleted; what was reverted.
