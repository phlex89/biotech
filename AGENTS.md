# AGENTS.md

## Project Purpose

This repository contains instructions, skills, prompts, scripts, and agent workflows to support the daily work of a biotechnology researcher.

The system should help with scientific writing, literature discovery, citation verification, research monitoring, grant/job scouting, idea generation, and process optimization. Favor practical workflows that save time and reduce errors over generic AI demonstrations.

## Operating Principles

- Keep the researcher in control. Agents may suggest, rewrite, summarize, and verify, but final scientific judgment remains human.
- Preserve scientific meaning. Editing agents must not alter claims, results, uncertainty, limitations, or interpretation unless explicitly asked.
- Prefer verifiable outputs. Every scientific claim, paper recommendation, or citation check should include enough metadata to be audited: title, authors, year, journal/source, DOI and/or PMID when available, and source URL.
- Treat citation hallucination as a serious failure. Never invent references. If a reference cannot be verified, mark it as unresolved instead of guessing.
- Separate evidence from interpretation. Reports should distinguish what sources say from what the agent infers.
- Protect confidential information. Do not upload unpublished manuscripts, peer-review material, grant applications, patient data, proprietary lab data, or NDA-covered documents to external tools unless the user explicitly confirms that it is allowed.
- Prefer narrow specialist agents over one broad assistant. Compose workflows from small skills that each have clear trigger conditions and output formats.
- Keep outputs actionable. Prefer tables, checklists, ranked findings, rewritten passages, and explicit next steps over long generic prose.

## Language And Writing Defaults

- Default user-facing communication may be in Italian.
- Scientific text, manuscript edits, abstracts, figure legends, responses to reviewers, and grant/job materials should usually be produced in polished technical English.
- For writing edits, provide:
  - a revised version;
  - a concise rationale for meaningful changes;
  - a list of any scientific ambiguities or claims that need human confirmation.
- Avoid over-polishing into vague academic style. Prioritize clarity, precision, concision, and discipline-appropriate terminology.

## Research And Source Workflow

When searching or verifying scientific literature:

- Prefer primary scholarly sources and reputable databases such as PubMed, Europe PMC, Semantic Scholar, OpenAlex, Crossref, publisher pages, clinical trial registries, and official funding portals.
- For biomedical and biotech topics, PubMed/PMC and DOI verification should usually be part of the workflow.
- For broad exploratory questions, review angles, grant framing, or strategic decisions, start with a multi-perspective pre-writing pass before drafting a long synthesis.
- Use commercial or web tools such as Elicit, Scite, Consensus, SciSpace, ResearchRabbit, Connected Papers, Rayyan, Covidence, NotebookLM, or BioRender as complements, not unquestioned authorities.
- Report search strategy when relevant: query terms, inclusion/exclusion criteria, date searched, databases/tools used, and known limitations.
- For source verification, classify each reference or claim as one of:
  - verified and supports the claim;
  - verified but only partially supports the claim;
  - verified but does not support the claim;
  - verified but contradicts the claim;
  - not found or unresolved.

## Suggested Skill Families

Initial skill families to build:

- `technical-english-editor`: improve technical English while preserving scientific meaning.
- `manuscript-structure-reviewer`: review paper/review structure, flow, argument, title, abstract, figure legends, and journal fit.
- `source-verifier`: verify references, DOI/PMID metadata, citation accuracy, and claim-source alignment.
- `literature-scout`: find relevant papers, reviews, methods, datasets, and reference clusters for a topic.
- `multi-perspective-research-brief`: create STORM-style pre-writing briefs that map perspectives, contradictions, blind spots, and verification queues.
- `daily-biotech-digest`: monitor selected topics and produce short recurring digests.
- `career-grants-scout`: find and filter jobs, fellowships, grants, and company opportunities.
- `research-idea-generator`: propose research questions, experiments, review angles, and startup ideas from documents plus recent literature.
- `lab-process-optimizer`: analyze protocols, spreadsheets, notes, and lab data to identify bottlenecks, risks, and optimization ideas.

## Agent Design Guidelines

- Each skill should define when it triggers, what inputs it expects, what tools/sources it may use, and the exact output format.
- Use deterministic scripts for repeated operations such as citation parsing, DOI lookup, PubMed retrieval, table normalization, and document conversion.
- Use multi-agent parallelism for broad literature searches, source verification, and competitive/job scouting when it reduces time and improves coverage.
- For codebase-heavy work performed by a high-cost frontier model, use the `/efficient-frontier` skill.
- Prefer incremental MVPs: create one useful workflow, test it on real examples, then refine before adding complexity.

## Deliverable Standards

Good deliverables should include:

- clear scope and assumptions;
- source list with verification status;
- concise findings ordered by importance;
- unresolved questions or weak evidence called out explicitly;
- recommended next actions.

Avoid:

- unsupported biomedical or clinical claims;
- invented citations;
- hiding uncertainty;
- uploading confidential content without permission;
- creating broad automations before the user has approved the topic filters and output format.

## Repository Hygiene

- Keep reusable instructions in `AGENTS.md` or skill folders.
- Store planning documents in `docs/` when they become substantial.
- Store scripts in `scripts/` and keep them focused on repeatable tasks.
- Keep examples in `examples/` only when they are useful for testing or demonstrating a workflow.
- Commit small, coherent changes with clear messages.
