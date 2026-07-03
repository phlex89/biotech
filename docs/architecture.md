# Biotech Agent Architecture

This repo is organized around small, auditable workflows rather than one broad
assistant. Each layer has a distinct purpose.

## Layers

### Project Instructions

`AGENTS.md` is the top-level contract. It defines scientific safety rules,
language defaults, source verification standards, and repository hygiene.

### Skills

`skills/<skill-name>/SKILL.md` contains installable Codex skills. A skill should
define:

- when it triggers;
- expected inputs;
- allowed and preferred tools or sources;
- an exact output format;
- quality checks and stop conditions.

Skills should be self-contained enough to work after installation under
`${CODEX_HOME:-$HOME/.codex}/skills`.

### Agent Prompts

`agents/` contains handoff templates for multi-agent workflows. These files are
not installed as Codex skills. Use them when a task benefits from parallel
specialists, such as one agent searching literature while another verifies
citations.

### Scripts

`scripts/` contains deterministic helpers. Prefer scripts for repeatable work:
citation parsing, DOI/PMID lookup, setup validation, table normalization, and
installation.

### Examples And Prompts

`examples/` and `prompts/` provide smoke-test inputs and reusable snippets. Keep
examples small and non-confidential.

## Reproducible Setup

A new machine should only need:

1. `git clone` of this repository;
2. Python 3 from the operating system or package manager;
3. `python3 scripts/validate_setup.py`;
4. `./scripts/install_skills.sh --link` for development or `--copy` for a
   static install.

No secret local paths should be required. If a future script needs API keys,
document the variable names and fallback behavior in this file and in the
script help text.

## Adding A New Skill

1. Create `skills/<skill-name>/SKILL.md`.
2. Use lowercase kebab-case for the folder and `name` frontmatter.
3. Add a direct, trigger-friendly `description`.
4. Define inputs, workflow, output format, and quality checks.
5. Add the skill to `skills/manifest.json`.
6. Add examples or eval prompts if they make regression testing easier.
7. Run `python3 scripts/validate_setup.py`.

## Multi-Agent Pattern

Use multi-agent parallelism only when it reduces time or improves coverage.
Good slices are:

- multi-perspective pre-writing;
- literature search;
- source verification;
- opportunity screening;
- manuscript structure review;
- lab workflow risk review.

Keep the orchestrator responsible for scientific judgment, conflict resolution,
and final synthesis. Delegated agents should return evidence, sources, commands
run, files changed, and unresolved risks.

## STORM-Style Pre-Writing

For broad research questions, review angles, grant framing, or strategic biotech
decisions, use a pre-writing pass before drafting. The pass should identify
domain-relevant perspectives, map contradictions, surface blind spots, and create
a verification queue for `literature-scout` and `source-verifier`.

This workflow is useful for breadth and framing, but it is not source
verification. Agreement between perspectives is only a signal to check, and
unverified claims must stay marked as unverified until DOI/PMID, PubMed,
Crossref, publisher, registry, or other authoritative checks support them.

## Confidentiality

Do not upload unpublished manuscripts, peer review material, grant applications,
patient data, proprietary lab data, or NDA-covered documents to external tools
unless the user explicitly confirms that it is allowed.

If confidentiality status is unclear, work locally and ask before using external
search, hosted AI tools, or file-upload services.
