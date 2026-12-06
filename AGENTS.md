# AGENTS.md

Rules for working on this repo, for every agent and every person. [CLAUDE.md](CLAUDE.md) points here.

## What this is

`principles` is a skills plugin: axioms, principles, and philosophies that make agents and people better at making things, in any medium, software or physical. It is meant to stay true as models grow more capable. Write rules that will still hold in a hundred years, and date the gates that will not.

Requirements:

- **Timeless rules, dated gates.** Every `SKILL.md` holds rules that rest on physics, perception, logic, and judgment, with no tools, products, versions, or prices. Playbooks may name platforms and numbers that change; date them, such as "Surface gates, dated 2026", so a reader knows when to recheck.
- **A bar, not an adjective.** A rule that judges quality names something a run or a reviewer can fail: a number with its method, a default with its replacement, or a reference the work is compared with. "Clean", "smooth", and "great" alone are not gates.
- **Principle, failure, check.** Every principle names the failure it prevents and a check that catches it, in the form that fits its skill: a table, a `Failure:` and `Check:` pair, a law, or a defaults list. The shape follows the subject. Only the medium skills share a shape, because every medium shares a structure. No test enforces a shape elsewhere: it would reward adding a table over naming a real failure, so a reader checks this rule.
- **Positive form.** Say what to do. A prohibition earns its place only when no positive form exists.
- **Imperative instructions.** An instruction says what to do. When it has an exception, state one concrete condition an agent can check, such as "skip only when an existing gate covers the change". "When it matters" and "where the stakes justify it" are not conditions: agents read them as permission to skip.
- **Honest status.** Write each claim as the kind it is, using the kinds of claim in `principles-ground`: law within stated assumptions, empirical regularity, heuristic, hypothesis, convention, or value. A heuristic states its limit. A hypothesis says how to test it. Mark the kind only where it changes how a reader should use the claim.
- **One fact, one place.** The six axes live in `skills/principles`. Other skills use them and never redefine them.
- **Self-contained.** Skills stand on their own: no links, and no reference to an outside project or product. A skill may carry files in its own folder, such as playbooks and briefs, and names them by path. A principle earns its place by its own failure and check, not by its source. Credit for adapted work lives in the README.
- **Scripts for a mechanical step.** A skill may carry a script when its method needs a mechanical step that an agent would otherwise rebuild each time, such as a search of every state. The script uses only the Python standard library and runs on Python 3.9 or later. Its skill may name that runtime and the file format the script writes. A root `test_<script>.py` runs it on a known-bad case.

## Files

```
skills/<name>/SKILL.md     the skills; skills/principles is the hub and owns the six axes
skills/principles/playbooks/  one playbook per task type, each ending in a Reply contract
skills/principles/review.md   the blind reviewer brief
skills/principles/worker.md   the rules every delegate reads first
install.py                 links skills on every machine
test_skills.py             mechanical checks of the rules in this file
test_install.py            install.py against a temp home
test_check_states.py       the state search in principles-verify on known-bad and known-good models
routing_model.py           the map routes as a state model for that search
test_routing_states.py     every route reaches a skill folder and every folder is reached
harnesses.py               built-in harness map from agent-hooks
README.md                  human entry point; lists every skill
.claude-plugin/            Claude Code plugin and marketplace manifests
.github/workflows/         CI runs the verify command on every push to main and every PR
```

## Hazards

- **Installed clone is live.** Agents load skills through links into `~/.agents/skill-repos/benpham3206__principles`. An edit there reaches every agent at once, unreviewed. Work in a separate clone or a worktree.
- **install.py writes outside the repo.** It links folders on this machine and, with `--all`, on others. Test it against a temp home, as `test_install.py` does; run `--check` before a real run.
- **Install works without agent-hooks.** `install.py` uses agent-hooks' `fanout.py` when installed and `harnesses.py` otherwise. `TestFreshMachine` runs the real installer in a blank home. `TestPosixScripts` skips where `/bin/sh` is absent, such as Windows; CI runs it on Linux. Refresh `harnesses.py` only from a reviewed upstream commit, and update its recorded commit and hash.
- **Some agent tools on Windows save new files as UTF-16.** Text editors and PowerShell show such a file normally; Python, git diffs, and CLIs reading stdin see NUL bytes. A markdown file once reached main this way. `test_skills.py` rejects NUL bytes in tracked markdown; check the bytes of any file an agent creates outside markdown.

## Use the skills on this repository

The cost of applying a principle must be justified by its expected improvement in the outcome. Use judgment to decide which principles to apply and which to skip.

This repo is built by its own skills. Before adding or changing a skill:

1. Run `principles-method`: intent, definition of done, the gate.
2. Write it.
3. Run `principles-verify` on it: three distances, six axes, taste faults, verification.
4. Before the pull request opens, get an independent review from a different model or person, and fix each material issue it finds. The author reviewing in another session is not independent.
5. A change is done when `principles-verify` and the independent review find no remaining material issue, and the skill reads as plain instructions to a capable stranger.

## Skill layout

```
skills/<name>/SKILL.md      one skill, frontmatter name equals folder name
skills/<name>/<script>.py   optional script; see Scripts for a mechanical step
skills/<name>/<file>.md     optional file the skill names by path, such as a playbook or brief
```

A playbook is an ordered list of steps for one task type. Each ends with a `**Reply:**` line: the exact contents of the hand-off, including each gate as passed, failed, or not run.

Frontmatter: `name` and `description`. A skill that only a person should start, such as `principles-mode`, also sets `disable-model-invocation: true`. The description front-loads what the skill is and lists only distinct triggers, under 45 words.

The first line under the title is `In one line:` followed by the skill's rule as one imperative sentence of 20 words or fewer. The description says when to load the skill; the one line says what to do.

Put what an agent most needs first. Some harnesses read only the first 60 to 120 lines of a skill, so laws, defaults, steps, and failures go above lookup tables.

### Medium skills

Every medium skill (`principles-visual`, `principles-sound`, `principles-motion`, `principles-touch`, `principles-language`, `principles-interaction`, `principles-information`, `principles-code`, `principles-machine`) follows the same shape, with `principles-visual` as the reference:

```
# <Medium>
<What a work in this medium is, and what the observer does first, in one or two sentences.>
## Laws of the medium     5 to 7 principles that hold across the axes
## Defaults to replace    the unchosen values that mark generic work
## Tree            ASCII tree: the six axes, then any branch only this medium needs
## <Axis>          one section per axis: table of Leaf | Principle | Failure | Check
```

## Writing rules

- Plain words, short sentences, active voice, one idea per sentence.
- Sentence-case headings. `-` for bullets. No em or en dashes. No curly quotes. No emoji.
- No filler. Delete any sentence that restates the heading or the sentence before it.
- Concrete words over these: crucial, delve, robust, comprehensive, seamless, leverage (as a verb), utilize, ensure, landscape.
- Name a mechanism or a number, never a feeling.
- Bold only defined terms.
- No notes about process. The reader sees only the principle.
- Keep personal machine names, local account paths, addresses, and hardware details out of public text, source defaults, and examples. Repository username attribution is allowed. Preserve working repository URLs and identifiers needed to migrate existing installations.

## Verify

`python3 -m unittest` runs the install tests, the skill checks, and the script tests. Run it before every commit; a change is not done until it passes. CI runs it on every pull request.

`test_skills.py` enforces frontmatter, name equals folder, description length, references that resolve, ASCII outside code fences, one `Pairs with:` line per skill, the medium skill shape, the stock vocabulary ban, the six axes in one place, every skill listed in the README and the map, no links in skills, and skill scripts that import only the standard library and have a root test. The other rules here need a reader. When a rule can be checked mechanically, add the check before adding more rules.

Every test guards a rule in this file or a hazard above, and its name or docstring says which. A test with no rule is deleted. The test law lives in `principles-verify`.

`test_routing_states.py` checks the shape of routing: every task in the map names a skill folder, every folder except the hub is a target in the map, and a skill in two map rows is a declared overlap.

## Git

Work on a branch and open a pull request. Never push to `main` without the owner's yes.
