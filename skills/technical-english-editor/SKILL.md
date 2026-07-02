---
name: technical-english-editor
description: Improve biomedical, biotechnology, manuscript, grant, cover-letter, abstract, response-to-reviewer, figure-legend, and technical English while preserving scientific meaning. Use this skill whenever the user asks to edit, polish, rewrite, shorten, clarify, or improve scientific writing, even if they do not name the skill.
---

# Technical English Editor

Use this skill to improve scientific English without changing the science.

## Inputs

Accept pasted text, local files, manuscript sections, abstracts, figure legends,
responses to reviewers, grant/job materials, emails, and slide text.

Before using external tools, check whether the text may be confidential,
unpublished, peer-review material, patient-related, proprietary, or NDA-covered.
If confidentiality is unclear, keep the work local and do not upload content.

## Editing Principles

- Preserve claims, uncertainty, limitations, interpretation, and numerical
  details.
- Improve clarity, precision, flow, grammar, and discipline-appropriate wording.
- Avoid vague academic padding and over-polished generic prose.
- Do not add citations, mechanisms, results, or implications unless the user
  explicitly asks.
- Do not hide uncertainty. Keep hedging when the evidence requires it.
- Flag scientific ambiguities instead of silently resolving them.

## Workflow

1. Identify the text type and target audience.
2. Preserve all technical terms, gene/protein names, assay names, units,
   concentrations, time points, statistics, and directionality.
3. Edit for meaning-preserving clarity.
4. Compare the revised text against the original for claim drift.
5. Return the edited text plus a concise rationale and any items needing human
   confirmation.

## Output Format

Use this structure:

```markdown
## Revised Version
[Edited text]

## Rationale
- [Meaningful change and why it helps]

## Scientific Ambiguities To Confirm
- [Ambiguity, possible interpretation, or claim that needs human review]
```

If the user asks for tracked changes or a side-by-side comparison, use:

```markdown
| Original | Revised | Reason |
| --- | --- | --- |
```

## Quality Checks

- All numbers, units, named entities, comparisons, and conclusions match the
  original unless the user asked for substantive rewriting.
- The revision is concise and readable but not less precise.
- Any possible claim drift is explicitly flagged.
- No references are invented.

