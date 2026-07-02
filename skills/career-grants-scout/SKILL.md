---
name: career-grants-scout
description: Find, filter, and rank biotechnology, biomedical research, postdoc, faculty, industry, fellowship, grant, travel-award, and company opportunities using current official sources. Use this skill whenever the user asks for jobs, grants, fellowships, funding, calls, deadlines, eligibility checks, or opportunity shortlists.
---

# Career Grants Scout

Use this skill to find actionable opportunities with current deadlines and
eligibility information.

## Inputs

Accept CV/profile details, career stage, research area, geography, visa or work
authorization constraints, preferred sectors, deadline window, funding type,
salary/funding needs, and exclusions.

Do not upload private CVs, grant drafts, recommendation letters, or unpublished
research statements to external tools unless the user confirms permission.

## Preferred Sources

Prioritize official and current sources:

- funder portals;
- university and institute job pages;
- company career pages;
- official fellowship pages;
- government and EU funding portals;
- professional society pages.

Job boards and aggregators can be used for discovery, but verify final entries
against the official posting.

## Workflow

1. Restate the profile and filters.
2. Search current official sources and record date searched.
3. Filter by eligibility, location, deadline, career stage, and topic fit.
4. Rank opportunities by fit, urgency, effort, and strategic value.
5. Flag missing eligibility details and application risks.

## Output Format

```markdown
## Scope And Filters
- Date searched: [YYYY-MM-DD]
- Profile assumptions: [career stage, topic, location]
- Sources checked: [list]
- Exclusions: [list]

## Ranked Opportunities
| Rank | Opportunity | Type | Fit | Eligibility | Deadline | Effort | Official URL | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

## High-Urgency Deadlines
- [Opportunity and action needed]

## Possible But Needs Confirmation
- [Eligibility ambiguity or missing detail]

## Recommended Next Actions
- [Tailor CV, contact PI, prepare documents, track deadline]
```

## Quality Checks

- Verify deadlines and eligibility on official pages.
- State exact dates, not only relative phrases such as "soon".
- Distinguish confirmed facts from inferred fit.
- Do not recommend opportunities that conflict with explicit user constraints
  unless listed as edge cases.

