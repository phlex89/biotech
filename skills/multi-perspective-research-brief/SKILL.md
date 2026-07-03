---
name: multi-perspective-research-brief
description: Create STORM-style multi-perspective biomedical or biotech research briefs before long reports, literature reviews, idea generation, grant angles, or strategic decisions; maps perspectives, contradictions, blind spots, and verification queues.
---

# Multi-Perspective Research Brief

Use this skill when a broad research question would otherwise produce a flat
consensus summary. The goal is to structure inquiry before writing: identify
the perspectives that matter, place them in tension, then route claims and
sources through verification.

This is inspired by STORM-style pre-writing: multi-perspective question asking,
contradiction mapping, outline-first synthesis, and critical review. It is not a
replacement for source verification or human scientific judgment.

## Inputs

Accept a topic, research question, manuscript or grant aim, disease area,
technology, assay, organism/model, target audience, role of the researcher,
decision context, date range, inclusion/exclusion criteria, and desired depth.

If the input includes unpublished data, grant strategy, peer-review material,
patient data, proprietary protocols, or confidential documents, do not use
external tools unless the user explicitly approves. Ask for a sanitized research
question when needed.

## Default Perspectives

Choose four to seven perspectives that fit the topic. For biomedical and
biotech work, useful defaults include:

- domain scientist: mechanism, evidence quality, and disciplinary consensus;
- methods reviewer: study design, statistics, model validity, and confounders;
- skeptical reviewer: strongest counterargument, null hypothesis, and failure
  modes;
- translational or clinical user: patient, clinician, workflow, and adoption
  constraints when relevant;
- lab or manufacturing practitioner: feasibility, reproducibility, cost, and
  operational bottlenecks;
- regulatory, ethics, or safety reviewer: compliance, safety, privacy, and
  deployment risk when relevant;
- commercial or funder perspective: incentives, market pull, funding fit, and
  who benefits;
- historical or adjacent-field perspective: analogies, prior failures, and
  lessons from related technologies.

Avoid generic personas when more precise domain perspectives are available.

## Workflow

1. Restate scope, decision context, confidentiality constraints, and evidence
   status.
2. Select the perspectives and explain why each one matters for this topic.
3. For each perspective, produce:
   - a two-sentence core position;
   - strongest evidence or rationale, clearly marked as verified, partially
     verified, or not yet verified;
   - the question that perspective would ask next;
   - the blind spot that perspective uniquely notices.
4. Build a contradiction map:
   - direct conflicts between perspectives;
   - apparent agreements;
   - weakly supported claims;
   - missing sixth-angle or omitted stakeholder;
   - one frontier question that would most change the conclusion.
5. Create a source and search plan:
   - PubMed/Europe PMC queries for biomedical claims;
   - Crossref/DOI/PMID checks for cited papers;
   - clinical trial registries, regulatory sources, or official funding portals
     when relevant.
6. Synthesize a brief only after the perspective and contradiction passes.
7. End with a peer-review pass that looks for source bias transfer,
   over-association of unrelated facts, unsupported biomedical claims, missing
   perspectives, and claims that require human confirmation.

## Output Format

```markdown
## Scope
- Date prepared: [YYYY-MM-DD]
- Research question:
- Decision context:
- Confidentiality status:
- Evidence status: [verified / partially verified / exploratory only]
- Limitations:

## Perspectives
| Perspective | Core Position | Strongest Evidence Or Rationale | Evidence Status | Question It Would Ask | Unique Blind Spot |
| --- | --- | --- | --- | --- | --- |

## Contradiction Map
| Conflict Or Agreement | Perspectives Involved | What Is At Stake | Current Evidence Strength | What Would Resolve It |
| --- | --- | --- | --- | --- |

## Synthesis
| Finding | Supporting Perspectives | Dissenting Perspectives | Confidence | Source Verification Needed | Practical Implication |
| --- | --- | --- | --- | --- | --- |

## Blind Spots And Frontier Question
- Missing perspectives:
- Weak claims:
- Frontier question:

## Verification Queue
| Claim Or Source To Check | Why It Matters | Suggested Tool Or Database | Required Metadata |
| --- | --- | --- | --- |

## Recommended Next Actions
- [Run literature-scout query, source-verifier check, experiment design, or human decision]
```

## Quality Checks

- Do not treat agreement across perspectives as proof. It is a signal to verify,
  not a conclusion.
- Do not invent citations. If a claim has no verified source, mark it as not yet
  verified and place it in the verification queue.
- Do not make clinical, safety, or regulatory recommendations without explicit
  evidence and appropriate caveats.
- Separate what sources say, what the perspectives infer, and what the agent
  recommends next.
- Prefer `literature-scout` for current paper discovery and `source-verifier`
  for DOI/PMID or claim-source checks.
