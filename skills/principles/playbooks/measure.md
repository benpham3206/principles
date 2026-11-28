### Improve a measure

For something slow, heavy, costly, unreliable, or inaccurate, including a trained model.

1. Define the measure and how you take it (`principles-measure`). Record the baseline over at least 5 runs and its spread.
2. Find what limits it before you change anything: profile, trace, or take it apart.
3. Change one thing at a time. Predict the effect, then measure it.
4. Keep a change only when its gain is larger than the spread and every guardrail still holds. Revert the rest (`principles-improve`).

For a model: keep the held-out set unseen until the final comparison; fix the seed; save the checkpoint, the config, and the data version with each result; compare against the baseline on the same split.

**Reply:** each number before and after, with runs and spread; what limits it now; what was reverted; what was not evaluated.
