### Change code

For new or changed behavior in code where the change adds no new screen, page, or other surface a person looks at: an option, an endpoint, a function, an output format.

1. Read the project's instructions. List each stated hazard and invariant this change touches.
2. Name the data shape and its states before the logic (`principles-code`).
3. Write a test for the behavior a user observes, and one for each hazard on your list. Watch each fail before the change.
4. Make the smallest change that passes them. Reuse what the code already has.
5. Update every doc that states the contract you changed: the README, the API notes, the project map.
6. Run the project's verify command on the real thing (`principles-verify`).

**Reply:** what changed for the user; each hazard on your list and the test that guards it; the verify command and its result; what is not checked.
