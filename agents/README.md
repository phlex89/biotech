# Specialist Agent Prompts

These files are handoff templates for multi-agent workflows. They are not
Codex skills and are not installed by `scripts/install_skills.sh`.

Use them when a task is broad enough to benefit from parallel work:

- `document-review-agent.md` for manuscript and writing review slices;
- `citation-verification-agent.md` for DOI/PMID and claim-source checks;
- `literature-search-agent.md` for literature discovery;
- `multi-perspective-research-agent.md` for STORM-style pre-writing,
  contradiction mapping, blind spots, and verification queues;
- `opportunity-scout-agent.md` for jobs, grants, fellowships, and calls;
- `lab-workflow-agent.md` for protocol and process analysis.

The orchestrator remains responsible for final scientific judgment, synthesis,
and checking that delegated outputs respect `AGENTS.md`.
