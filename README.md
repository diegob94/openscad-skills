# openscad-skills

A collection of [agent skills](https://agentskills.io) for working with OpenSCAD.

| Skill | What it does | Requires |
|---|---|---|
| [`openscad-drawing`](skills/openscad-drawing/SKILL.md) | Makes dimensioned engineering drawings (SVG, true-size PDF, PNG) from OpenSCAD models, with orthographic views, sections, hole callouts, a title block and parameter drawings. | the `scaddraw` command (via [uv](https://docs.astral.sh/uv/)), OpenSCAD 2021.01 or newer, `rsvg-convert` for PDF and PNG |
| [`openscad-design`](skills/openscad-design/SKILL.md) | Writes models whose parameters work in the Customizer: tabs, descriptions, sliders, dropdowns, checkboxes and hidden internal values. | OpenSCAD 2019.05 or newer |

## Installation

The `openscad-drawing` skill needs the `scaddraw` command, a Python package installed as a [uv](https://docs.astral.sh/uv/) tool:

```bash
uv tool install git+https://github.com/diegob94/openscad-skills
```

From a local checkout use `uv tool install .` instead. Drawing scripts are run with `scaddraw drawing.py [-D name=value ...]`, which makes `from scaddraw import Model, View, Sheet` work. A complete example is in [`examples/plate`](examples/plate): `cd examples/plate && scaddraw drawing.py`.

The skills are installed separately:

Install with [`gh skill install`](https://cli.github.com/manual/gh_skill_install), part of recent versions of the GitHub CLI. For Claude Code:

```bash
gh skill install diegob94/openscad-skills openscad-drawing --agent claude-code --scope project
```

```bash
gh skill install diegob94/openscad-skills openscad-design --agent claude-code --scope project
```

`--scope project` (the default) installs the skill into the current git repository, for that project only. `--scope user` installs it into your home directory, making it available in every project.

For another agent, change the `--agent` value; `gh skill install --help` lists the supported ones.
