# principles

A library of skills for agents and the people who work with them. Use them to make decisions, create work, and check the result in any medium. Each skill names a principle, the failure it prevents, and a check.

## The loop

Set the goal, check assumptions, make, predict, test, then learn and revise. Start with the hub, `principles`: it holds the non-negotiables, one playbook per task type, and the map to every other skill.

## Skills

- Medium: `principles-visual`, `principles-sound`, `principles-motion`, `principles-touch`, `principles-language`, `principles-interaction`, `principles-information`, `principles-code`, `principles-machine`.
- Bar: `principles-reference`, `principles-failures`.
- Creation: `principles-design`, `principles-synthesize`, `principles-integrate`, `principles-ecosystem`, `principles-world`, `principles-distribute`.
- Decisions: `principles-scope`, `principles-ground`, `principles-research`, `principles-method`, `principles-represent`, `principles-invert`, `principles-horizons`.
- Evaluation: `principles-measure`, `principles-verify`, `principles-craft`, `principles-secure`, `principles-reliability`.
- Learning: `principles-lessons`, `principles-refine`, `principles-improve`, `principles-simplify`, `principles-loop`, `principles-compound`.
- People and agents: `principles-counsel`, `principles-mind`.
- Skills and closeout: `principles-create`, `principles-tidy`.
- Mode: `principles-mode` runs one task to its hand-off without check-ins.

## Install

- Ask your coding agent: `Install the principles skills from https://github.com/benpham3206/principles by following the Install section of its README.`
- In Claude Code, install the plugin instead: `/plugin marketplace add benpham3206/principles`, then `/plugin install principles@principles`.
- By hand, you need Python 3.9 or later and git (use `python` on Windows): `git clone https://github.com/benpham3206/principles`, then `cd principles && python3 install.py --pull`. This links each skill into every coding agent's skills folder. Run it again to update. `python3 install.py --check` is a dry run that exits 1 when anything would change.

## Uninstall

The plugin uninstalls with `/plugin uninstall principles@principles`. For `install.py`:

1. Remove the skill links that lead to `~/.agents/skill-repos/benpham3206__principles`, first in each harness skills folder (see `SKILL_DIRS` in `harnesses.py`), then in `~/.agents/skills`. Keep real folders and links to other clones.
2. Move `~/.agents/skill-repos/benpham3206__principles` to Trash. Keep any local work you need.

## Credits and license

- `principles-scope` adapts the depth prompt in [Felix Rieseberg's tutorial on ambition](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/).
- `principles-lessons` adapts `correct` from pstack.
- `principles-mode` and the state check in `principles-verify` adapt `poteto-mode` and `statechart` from poteto's [pstack](https://github.com/cursor/plugins/tree/main/pstack).
- Parts of `principles-code` and `principles-measure` adapt pstack's [principles and benchmark checklist](https://github.com/cursor/plugins/tree/fd268b808c786469e6dd8c8d9db864d0de4d669e/pstack/skills).
- License: MIT. See [LICENSE](LICENSE).
