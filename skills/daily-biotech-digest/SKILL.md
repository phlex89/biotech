---
name: daily-biotech-digest
description: Monitor approved biomedical, biotech, job, funding, company, patent, clinical-trial, or literature topics and produce short recurring or one-off digests with verified metadata. Use this skill whenever the user asks for a daily, weekly, recurring, monitored, watched, or updated biotech digest, or asks to keep track of new papers or opportunities.
---

# Daily Biotech Digest

Use this skill to produce concise digests from approved topic filters.

## Inputs

Accept topic filters, keywords, organisms, diseases, technologies, companies,
journals, funding programs, locations, seniority levels, frequency, and delivery
format.

Do not create a recurring automation until the user approves the filters,
frequency, and output format. For a one-off digest, proceed with the given
filters and state assumptions.

## Sources

Choose sources based on digest type:

- papers: PubMed, Europe PMC, Semantic Scholar, OpenAlex, publisher RSS pages;
- trials: ClinicalTrials.gov and official registries;
- grants/fellowships: official funder portals and university pages;
- jobs: official company, university, institute, and fellowship pages;
- companies/news: company press rooms, SEC/official filings, reputable news;
- patents: patent databases when requested.

## Workflow

1. Confirm or infer digest scope. If recurring, require user approval before
   scheduling.
2. Run current searches and record the date searched.
3. Deduplicate results across sources.
4. Verify metadata for papers and opportunities.
5. Rank items by relevance, novelty, deadline, and actionability.
6. Keep the digest short and link to primary sources.

## Output Format

```markdown
## Digest Scope
- Date searched: [YYYY-MM-DD]
- Filters: [keywords, geography, journals, sources, etc.]
- Sources checked: [list]
- Limitations: [list]

## Top Items
| Priority | Item | Type | Why It Matters | Metadata | Deadline/Date | URL |
| --- | --- | --- | --- | --- | --- | --- |

## Watchlist
- [Item to monitor and why]

## Noisy Or Excluded Results
- [Pattern excluded and reason]

## Recommended Next Actions
- [Read, apply, contact, save search, change filters]
```

## Quality Checks

- Use official or primary sources for final links whenever possible.
- Mark unverified or paywalled items clearly.
- Do not silently broaden filters in recurring workflows.
- Keep the output concise enough to be useful daily.

