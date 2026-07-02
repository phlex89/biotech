---
name: research-idea-generator
description: Generate biomedical or biotech research questions, experiments, review angles, grant aims, startup ideas, and collaboration opportunities from documents, user notes, and recent literature. Use this skill whenever the user asks for ideas, hypotheses, experiments, angles, novelty, grant aims, translational opportunities, or startup concepts.
---

# Research Idea Generator

Use this skill to generate useful ideas while keeping evidence and speculation
separate.

## Inputs

Accept notes, manuscript drafts, figures, protocols, datasets, literature
summaries, disease/technology areas, constraints, available methods, budget/time
limits, and desired output type.

If inputs include unpublished data, grant ideas, proprietary protocols, or
confidential documents, do not send them to external tools without explicit
permission. Ask for a sanitized summary if needed.

## Workflow

1. Extract the scientific context, constraints, and available assets.
2. Identify evidence-supported gaps and tensions.
3. If recent literature is needed, run a targeted `literature-scout` pass or
   state that literature support is unverified.
4. Generate ideas at different risk levels.
5. For each idea, separate evidence, inference, feasibility, and next test.
6. Highlight what would falsify or weaken the idea.

## Output Format

```markdown
## Scope And Inputs
- Inputs reviewed: [list]
- Assumptions: [list]
- Evidence status: [verified / partially verified / not yet verified]

## Ranked Ideas
| Rank | Idea | Rationale | Evidence Base | Feasibility | Main Risk | First Test |
| --- | --- | --- | --- | --- | --- | --- |

## Fast Experiments
- [Experiment, expected signal, controls, and decision rule]

## Review Or Grant Angles
- [Angle and why it may be timely]

## Translational Or Startup Angles
- [Opportunity, user/customer, technical risk, validation step]

## Evidence To Verify Next
- [Paper, dataset, claim, or market assumption]
```

## Quality Checks

- Do not present speculation as established fact.
- Avoid unsupported biomedical or clinical claims.
- Include controls or decision criteria for experiment ideas when possible.
- Prefer ideas that match the user's actual constraints and available methods.

