---
name: principles
description: Choose principles for the task and use the six axes of made things. Use when starting a design, build, review, or decision, or when unsure which skill applies.
---

# Principles

In one line: Set the goal, build the smallest complete version, test it against reality, and use axes where they matter.

Use this map to pick the skills the task needs and to examine each choice that is costly or hard to undo. The six axes apply across media; treat them as prompts, not a checklist. Consider an axis when it could change the result or its risks, then check consequential choices against reality.

```
Set the goal -> Check assumptions -> Make -> Predict -> Test
     ^                                                  |
     +--------------- Learn and revise <-----------------+
```

Use `principles-method` to scale the work to its consequences. Load the skills the task needs.

## Choose a skill

| Task | Skills |
|---|---|
| Run one task from the first message to the hand-off | `principles-mode`, which a person starts by name |
| Scale the work to its consequences | `principles-method` |
| Establish what is true | `principles-ground` for inference; `principles-research` for finding and synthesizing sources |
| Define, collect, and compare measurements, and design experiments | `principles-measure` |
| Diagnose a failure in use | `principles-lessons` for the timeline and causes; `principles-measure` for a baseline before trusting a signal; `principles-ground` for competing explanations |
| Set the bar before making | `principles-reference` for the real work to match, measured; `principles-failures` for numbered gates written before the build |
| Work in a medium | `principles-visual`, `principles-sound`, `principles-motion`, `principles-touch`, `principles-language`, `principles-interaction`, `principles-information`, `principles-code`, `principles-machine` |
| Create and connect | `principles-design` for choosing an approach; `principles-synthesize` for new approaches; `principles-integrate` for joining parts and proving the whole works; `principles-ecosystem` for pieces others adopt and extend; `principles-world` for one coherent place; `principles-distribute` for reaching people |
| Deepen a task brief before execution | `principles-scope` for professional methods, primary material, and outside validation; return a rewritten prompt for review |
| Structure a decision | `principles-represent` for a useful problem structure; `principles-invert` before adopting a rule, test, standard, or plan, and for working backward; `principles-horizons` for consequences; `principles-craft` for value trade-offs and the quality bar |
| Check the result | `principles-verify` for evidence and for checking every reachable state; `principles-craft` for the quality bar; `principles-secure` for misuse; `principles-reliability` for failures, recovery, and staged release of changes |
| Learn and improve | `principles-lessons` for events; `principles-refine` for revising toward a quality bar; `principles-improve` for measured gains; `principles-simplify` for less complexity, such as a change that touches many parts; `principles-loop` for cycles: dogfooding your own work, user lifecycles, feedback, and control; `principles-compound` for momentum carried from one cycle to the next, including bootstrapping each tool with the last |
| Help people and agents | `principles-counsel` for advice, teaching, and growth; `principles-mind` for agent design |
| Extend and close the work | `principles-create` for adding a family skill; `principles-tidy` for task cleanup, documentation, and tool discovery |

## The six axes

| Axis | The question | Visual | Sound | Language | Interaction | Code | Machine |
|---|---|---|---|---|---|---|---|
| **Form** | What shape does it take? | shape, scale, proportion | pitch, interval, envelope | word, sentence length | targets, affordances | types, interfaces | geometry, tolerance, fit |
| **Material** | What is it made of? | color, texture, roughness | timbre, resonance | diction, register | states, feedback | language, data structures, dependencies | alloy, polymer, finish |
| **Energy** | What drives it, and how hard? | light, intensity, falloff | dynamics, attack | emphasis, stress | response, effort, latency | compute, memory, power | work, power, leverage, loads, heat |
| **Observer** | Who meets it, from where? | viewpoint, focus, exposure | listener, room, speaker | reader, prior knowledge | user, context, ability | caller, maintainer, operator | user, operator, inspector, sensor |
| **Composition** | How are the parts arranged? | hierarchy, spacing, balance | arrangement, mix | structure, order | flow, information architecture | modules, coupling, data flow | assembly, load paths, interfaces |
| **Time** | How does it change? | motion, transition | rhythm, tempo, decay | pacing, narrative order | sequence, undo, learning | lifecycle, concurrency, versions | wear, fatigue, maintenance |

The columns are examples; every medium skill applies the same six axes. Choose an axis on purpose when it can affect the result. On the other axes, keep a well-tested default.

## Using the axes

1. State intent in one sentence: the purpose, the observer, and the one constraint that binds hardest. If you cannot, run `principles-method` first. When several observers need different things, such as a user, an operator, and an outside maker, say which wins.
2. Load the medium skill. Consider each axis; explain choices that could change the result or its risks.
3. Make the smallest complete version. Address each axis that can change the result before polishing.
4. Use `principles-verify` at the depth that `principles-method` sets for the task's consequence. Use `principles-refine` to fix the most important gap first.

Done means the work meets its intent and `principles-verify` finds no material issue. State the choices and remaining gaps that matter to the result.

## Shared principles

- **Contrast** carries meaning. Perception detects difference, not absolute level. When everything is emphasized, nothing is.
- **Hierarchy** puts one thing first. The observer should know where to start within a second.
- **Proportion** beats size. Relationships between parts read before the parts do.
- **Consistency** builds a language. Break it only to say something.
- **Subtraction** finds the work. Remove parts until removing more would break a stated requirement. Margin and redundancy that guard against failure are requirements.
- **No ruin.** A loss that cannot be undone ends every later gain. Before an irreversible act, have a way back that has been tried.
- **Constraint** creates form. A limit chosen early forces a coherent design; a limit met late forces a patch.
- **The observer completes the work.** Design for their real position, knowledge, attention, and body.
- **Craft lives in the details nobody asked for.** The observer feels them without naming them. Spend that care in proportion to the consequences.
- **Time is an axis.** Everything is met in sequence, changes, and wears.
- **Repetition changes value.** Judge each moment at the frequency it recurs. Friction compounds and novelty fades by the hundredth meeting.
- **Ground truth lives outside language.** Measure, test, or simulate before you believe a description, your own included.
