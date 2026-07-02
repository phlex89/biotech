---
name: source-verifier
description: Verify scientific references, DOI and PMID metadata, citation accuracy, bibliography entries, and claim-source alignment for biomedical and biotech writing. Use this skill whenever the user asks to check citations, validate references, find DOI or PMID values, confirm whether a paper supports a claim, or detect hallucinated sources.
---

# Source Verifier

Use this skill when citation hallucination or claim-source mismatch would be a
serious failure.

## Inputs

Accept reference lists, DOI/PMID lists, citation tables, claims with supporting
sources, manuscript excerpts, or local files.

If the text is confidential or unpublished, avoid uploading it. You may still
verify public identifiers such as DOI and PMID.

## Preferred Sources

Use primary and auditable sources where possible:

- PubMed and PubMed Central;
- Crossref;
- Europe PMC;
- publisher pages;
- DOI resolver pages;
- clinical trial registries when the claim is trial-related.

Commercial discovery tools may be useful for hints, but do not treat them as
verification authorities.

If this repository is available, use `scripts/verify_sources.py` for repeatable
DOI/PMID metadata checks when appropriate.

## Verification Classes

Classify each item as exactly one of:

- `verified and supports the claim`;
- `verified but only partially supports the claim`;
- `verified but does not support the claim`;
- `verified but contradicts the claim`;
- `not found or unresolved`.

For plain reference metadata checks without a claim, use:

- `metadata verified`;
- `metadata mismatch`;
- `not found or unresolved`.

## Workflow

1. Parse each reference, DOI, PMID, URL, and claim-source pair.
2. Search authoritative sources first.
3. Compare title, authors, year, journal/source, DOI, PMID, and URL.
4. If a claim is provided, inspect whether the source actually supports it.
5. Mark unresolved items explicitly. Do not infer missing metadata by guessing.
6. Report search date, databases/tools used, and limitations.

## Output Format

```markdown
## Search Strategy
- Date searched: [YYYY-MM-DD]
- Sources used: [PubMed, Crossref, publisher pages, etc.]
- Query terms or identifiers: [brief list]
- Limitations: [access limits, unresolved items, paywalls]

## Verification Table
| Item | Status | Corrected Metadata | DOI | PMID | Source URL | Evidence Notes |
| --- | --- | --- | --- | --- | --- | --- |

## Claim-Source Alignment
| Claim | Source | Classification | Evidence | Concern |
| --- | --- | --- | --- | --- |

## Unresolved Items
- [Reference or claim and what was tried]

## Recommended Fixes
- [Bibliography corrections, claim revisions, or sources to replace]
```

## Quality Checks

- Every verified source includes enough metadata to audit: title, authors, year,
  journal/source, DOI and/or PMID when available, and URL.
- Unresolved items are not filled in from memory.
- Evidence notes distinguish what the source says from your interpretation.
- If access is limited, say so.

