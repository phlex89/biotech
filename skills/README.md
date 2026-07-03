# Skills

Each folder with a `SKILL.md` file is an installable Codex skill.

## Install

```bash
./scripts/install_skills.sh --link
```

Use `--copy` for a static install.

## Initial Skill Families

| Skill | Purpose |
| --- | --- |
| `technical-english-editor` | Improve scientific English while preserving meaning. |
| `manuscript-structure-reviewer` | Review manuscript structure, argument, title, abstract, figures, and journal fit. |
| `source-verifier` | Verify references, DOI/PMID metadata, and claim-source alignment. |
| `literature-scout` | Find and rank relevant literature, reviews, methods, datasets, and reference clusters. |
| `multi-perspective-research-brief` | Create STORM-style pre-writing briefs with perspectives, contradictions, blind spots, and verification queues. |
| `daily-biotech-digest` | Produce concise recurring or one-off digests for approved topic filters. |
| `career-grants-scout` | Find and screen jobs, fellowships, grants, and company opportunities. |
| `research-idea-generator` | Generate research questions, experiments, review angles, and startup ideas. |
| `lab-process-optimizer` | Analyze protocols, spreadsheets, and lab workflows for bottlenecks and risks. |

## Authoring Standard

Every skill should include:

- trigger conditions in the `description` frontmatter;
- accepted inputs;
- preferred sources and tools;
- a concrete output format;
- quality checks;
- confidentiality and citation safeguards when relevant.
