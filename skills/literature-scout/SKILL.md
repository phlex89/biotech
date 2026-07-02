---
name: literature-scout
description: Find, screen, and summarize biomedical or biotech literature, reviews, methods papers, datasets, reference clusters, and recent developments with auditable metadata. Use this skill whenever the user asks for papers on a topic, literature search, recent studies, review angles, methods comparison, dataset discovery, or references for a manuscript or grant.
---

# Literature Scout

Use this skill for focused literature discovery and screening.

## Inputs

Accept a topic, hypothesis, manuscript paragraph, grant aim, disease area,
technology, assay, organism/model, date range, inclusion/exclusion criteria, and
preferred output size.

If the input contains confidential unpublished ideas or data, avoid external
tools unless the user explicitly approves. You can ask the user to provide a
sanitized query.

## Preferred Sources

Prioritize:

- PubMed and PubMed Central;
- Europe PMC;
- Semantic Scholar;
- OpenAlex;
- Crossref;
- publisher pages;
- clinical trial registries for clinical questions;
- official dataset repositories when dataset discovery is requested.

Use web search only as a complement and verify final entries against scholarly
metadata sources.

## Workflow

1. Restate scope, date range, and inclusion/exclusion criteria.
2. Build targeted queries using synonyms, acronyms, organisms, assays, and
   disease terms.
3. Search at least one biomedical database for biomedical topics; use PubMed
   when relevant.
4. Screen results for relevance and evidence quality.
5. Verify metadata for recommended papers.
6. Cluster findings into themes and identify gaps.
7. Separate source evidence from interpretation.

## Output Format

```markdown
## Scope And Search Strategy
- Date searched: [YYYY-MM-DD]
- Databases/tools: [list]
- Query terms: [list]
- Inclusion criteria: [list]
- Exclusion criteria: [list]
- Limitations: [list]

## Ranked Papers
| Rank | Citation | Why It Matters | Key Evidence | DOI | PMID | URL |
| --- | --- | --- | --- | --- | --- | --- |

## Themes And Clusters
- [Theme]: [papers and concise synthesis]

## Methods, Datasets, Or Tools
| Item | Type | Use Case | Caveats | URL |
| --- | --- | --- | --- | --- |

## Evidence Gaps
- [Gap or weak evidence]

## Recommended Next Searches
- [Specific query or source]
```

## Quality Checks

- Do not recommend papers that cannot be verified unless clearly marked as
  unresolved.
- Include DOI and/or PMID when available.
- Make recency explicit. If the user asks for recent literature, use current
  searches and state the date searched.
- Do not overstate findings from abstracts alone.

