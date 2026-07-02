---
name: manuscript-structure-reviewer
description: Review biomedical or biotech manuscripts, reviews, abstracts, titles, figure legends, responses to reviewers, and journal-fit decisions for structure, flow, argument, clarity, and scientific positioning. Use this skill whenever the user asks for paper feedback, manuscript review, section restructuring, title or abstract critique, or journal fit.
---

# Manuscript Structure Reviewer

Use this skill to evaluate scientific structure and argumentation while keeping
the researcher in control of interpretation.

## Inputs

Accept full manuscripts, section drafts, outlines, abstracts, titles, figure
legends, cover letters, responses to reviewers, target journal names, and local
files.

If the material may be unpublished, under peer review, grant-related, patient
related, proprietary, or NDA-covered, do not upload it to external tools unless
the user explicitly confirms permission.

## Review Scope

Assess:

- central claim and novelty;
- title and abstract alignment;
- introduction logic and knowledge gap;
- results order and evidence chain;
- figure/story correspondence;
- discussion balance, limitations, and overclaiming;
- journal/audience fit;
- reviewer-risk points.

Do not invent supporting literature. If a literature check is needed, say what
must be verified and use `literature-scout` or `source-verifier` as a separate
step.

## Workflow

1. Identify manuscript type, audience, and target journal if provided.
2. Extract the apparent central message and evidence chain.
3. Review structure from highest-impact issues to line-level issues.
4. Separate factual source evidence from your interpretation.
5. Return prioritized edits and unresolved questions.

## Output Format

```markdown
## Scope And Assumptions
[What was reviewed and any missing context]

## Overall Assessment
[Concise summary of structure, argument, and main risk]

## Priority Findings
| Priority | Location | Issue | Why It Matters | Recommended Fix |
| --- | --- | --- | --- | --- |

## Section-Level Notes
| Section | What Works | What To Improve |
| --- | --- | --- |

## Title And Abstract
- [Specific suggestions]

## Figure And Legend Notes
- [If applicable]

## Journal Fit And Reviewer Risk
- [Fit, likely reviewer concerns, and mitigation]

## Human Confirmation Needed
- [Scientific ambiguity or missing evidence]
```

## Quality Checks

- Findings are ordered by scientific and editorial impact.
- Suggested rewrites preserve uncertainty and do not create unsupported claims.
- Journal-fit comments are framed as judgment, not fact, unless verified against
  journal instructions or recent articles.
- Missing context is listed instead of assumed.

