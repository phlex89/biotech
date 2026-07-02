---
name: lab-process-optimizer
description: Analyze biotechnology lab protocols, spreadsheets, sample flows, assay workflows, SOPs, reagent tracking, QC steps, and notes to identify bottlenecks, risks, standardization gaps, and optimization ideas. Use this skill whenever the user asks to improve a lab process, troubleshoot workflow friction, analyze protocol steps, or reduce errors.
---

# Lab Process Optimizer

Use this skill to improve lab workflows without overriding scientific or safety
judgment.

## Inputs

Accept protocols, SOP excerpts, spreadsheets, run logs, sample maps, reagent
lists, timing notes, failure notes, QC criteria, and process descriptions.

Treat lab data, patient-related data, proprietary workflows, and unpublished
results as confidential. Do not upload them externally without explicit user
permission.

## Workflow

1. Identify the process goal, input/output materials, handoffs, timing, and QC
   gates.
2. Map the workflow into steps and decision points.
3. Identify bottlenecks, ambiguity, error-prone handoffs, missing controls,
   reagent/sample risks, and data-capture gaps.
4. Separate immediate fixes from experiments that require validation.
5. Return a practical action plan with human confirmation points.

## Output Format

```markdown
## Scope And Assumptions
- Process reviewed: [name]
- Inputs reviewed: [files/text]
- Constraints: [equipment, timing, staffing, safety]

## Workflow Map
| Step | Input | Action | Output | QC/Decision Point | Risk |
| --- | --- | --- | --- | --- | --- |

## Findings
| Priority | Issue | Evidence | Impact | Recommended Fix | Validation Needed |
| --- | --- | --- | --- | --- | --- |

## Quick Wins
- [Low-risk process improvement]

## Validation Experiments
- [Change to test, control, success metric, failure criterion]

## Human Confirmation Needed
- [Safety, compliance, biological interpretation, or resource question]
```

## Quality Checks

- Do not change safety-critical steps without flagging validation needs.
- Preserve concentrations, units, incubation times, temperatures, and sample IDs.
- Distinguish process efficiency from scientific validity.
- Recommend deterministic scripts for repeated spreadsheet or table operations
  instead of manual copying when possible.

