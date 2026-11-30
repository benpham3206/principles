---
name: principles-reference
description: Name the real work to match, measure it, and save the numbers and an image in the project before building. Use before making anything people will see, hear, hold, or compare with other work.
---

# Reference

In one line: Name the best real work to match, measure it, and build against those numbers, not memory.

A **reference** is a finished work, outside your own head, that sets the bar for one property of what you are making. Without one, a maker tends to return the most common answer it has seen: the default layout, the stock palette, the usual timing.

Pick a reference before building work that will be seen, heard, held, or compared. Skip it only when the project already holds one for the property, or the change cannot alter what a person perceives; say which in one line.

## Steps

1. **Name what must be matched.** List the two to four properties the work will be judged on, such as the first screen, a control's feel, a transition, a sound's loudness, a part's fit.
2. **Pick one reference per property.** Choose the best existing work at that specific property, the one the user would compare yours with. A reference the owner names wins. The most famous work in the category is often not the best at the property. Prefer work that has held its value over years; a reference from this season alone may be fashion.
3. **Get the real thing.** Take a screenshot, recording, sample, drawing, or the object itself, at its real size. A description from memory is not a reference. If you cannot reach it, mark the bar as unverified and say what access would verify it. Save a capture in the project only where its rights and confidentiality allow; otherwise record where it is and keep only your measurements.
4. **Measure what the bar depends on,** with the conditions of each measurement: content, viewing distance, playback level, load (`principles-measure`). Record sizes, spacing, type scale, colors, timing and curves, latency, loudness, force, and tolerance. For writing: length, sentence length, structure, and what the reader can do after one pass. For code: the size of the interface, the error messages, and the time to a first result. A number carries over only where your conditions match. "Fade: gain (1 - t/T)^4, T = 280 ms, measured from a capture" is a measurement. "Smooth fade" is not.
5. **Decide what to take and what to leave.** Take the mechanism: the proportion, the timing, the order, the behavior. Leave the identity: names, logos, signature colors, and anything that would make the work pass as someone else's.
6. **Name the default.** Write the version you would make without the reference, in one line. Say how the reference departs from it. That departure is what your work must keep.
7. **Save it in the project,** in the format below, beside the work. Put the measured numbers into the failure list as gates (`principles-failures`).
8. **Compare side by side.** Put your work beside the reference, at the same size, under the same conditions. Where yours departs from it in a way the intent does not explain, such as a weaker main idea, flatter hierarchy, or a choice closer to the default, that is the first fix. Matching the reference's amount of content is not the goal. Fix the largest difference first: structure, then hierarchy, then motion or timing, then detail.
9. **Hand the comparison to a fresh reviewer** for consequential work. Give them the work and the reference only, never your reasons. Ask for the one difference that matters most.

## Format

Save it as `reference.md`, with its images beside it.

```
# Reference: <what is being made>

Property: <what is judged>
Match: <the work>, for <the specific thing>. Source: <image or recording in this folder>, taken <date>.
Measured: <quantity: value (method)>; ...
Take: <mechanism>. Leave: <identity>.
Default to avoid: <the version you would make without it>.

(one block per property)
```

## Principles

| Principle | Failure | Check |
|---|---|---|
| Outside the maker | Work matches the maker's memory of quality, which tends toward the average | Is the reference a file or object in the project, not a recollection? |
| Best at the property | A famous work is copied where it is ordinary | Why is this reference the best at this specific property? |
| Numbers, not adjectives | "Clean" and "smooth" pass any version | Does each property have a measured value and a method? |
| Mechanism, not identity | The work passes as someone else's, or copies a surface with no reason | Which parts are taken, which are left, and why? |
| Departure from default | The work drifts back to the stock answer during the build | Is the default written down, and does the result still depart from it? |
| Side by side | A version judged alone looks finished | Was it compared beside the reference at the same size? |

Pairs with: before `principles-failures`, `principles-craft`, `principles-visual`; after `principles-design`, `principles-research`.
