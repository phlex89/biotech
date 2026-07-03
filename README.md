# Biotech Research Agent Workflows

This repository contains reusable Codex skills, agent prompts, scripts, and
examples for the daily work of a biotechnology researcher.

The goal is practical assistance: scientific writing, literature discovery,
citation verification, research monitoring, opportunity scouting, idea
generation, and lab workflow optimization. The setup favors verifiable outputs,
small specialist workflows, and reproducible installation on a new machine.

## Quick Start

From a fresh clone:

```bash
cd biotech
python3 scripts/validate_setup.py
./scripts/install_skills.sh --link
```

Use `--copy` instead of `--link` if you want a static install under
`${CODEX_HOME:-$HOME/.codex}/skills`.

```bash
./scripts/install_skills.sh --copy
```

If a target skill already exists and was not previously installed by this repo,
the script stops unless you pass `--force`.

The install script only installs folders under `skills/` that contain a
`SKILL.md` file. It skips repo-only metadata such as `skills/README.md` and
`skills/manifest.json`.

## Repository Layout

```text
AGENTS.md                 Project-level operating instructions
README.md                 Setup and maintenance guide
docs/                     Architecture and workflow notes
skills/                   Installable Codex skills
agents/                   Reusable specialist agent handoff prompts
scripts/                  Deterministic helper scripts
examples/                 Small examples for testing workflows
prompts/                  Reusable prompt snippets and templates
```

## Core Workflow

1. Pick the narrowest skill that fits the task.
2. Keep confidential or unpublished material local unless the researcher
   explicitly approves external tools.
3. For broad or strategic research questions, use a multi-perspective
   pre-writing pass before drafting a long synthesis.
4. Verify scientific claims and citations through primary scholarly sources
   whenever possible.
5. Separate source evidence from interpretation.
6. Return actionable outputs: tables, checklists, ranked findings, rewritten
   text, and explicit next steps.

## Installed Skills

The initial skill families are:

- `technical-english-editor`
- `manuscript-structure-reviewer`
- `source-verifier`
- `literature-scout`
- `multi-perspective-research-brief`
- `daily-biotech-digest`
- `career-grants-scout`
- `research-idea-generator`
- `lab-process-optimizer`

See `skills/README.md` and `skills/manifest.json` for details.

## Maintenance

Run the validation script after changing any skill, agent prompt, or manifest:

```bash
python3 scripts/validate_setup.py
```

For deterministic source checks, use:

```bash
python3 scripts/verify_sources.py references.txt --format markdown
```

This helper can verify DOI and PMID metadata through Crossref and PubMed when
network access is available. It marks unresolved records instead of guessing.
