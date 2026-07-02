#!/usr/bin/env python3
"""Verify DOI and PMID metadata without third-party dependencies.

This is a helper, not a replacement for scientific judgment. It extracts DOI
and PMID identifiers from input lines, queries Crossref and PubMed when network
access is available, and marks unresolved records rather than guessing.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable


DOI_RE = re.compile(r"\b(10\.\d{4,9}/[-._;()/:A-Z0-9]+)", re.IGNORECASE)
PMID_RE = re.compile(r"\bPMID[:\s]*([0-9]{4,12})\b", re.IGNORECASE)
BARE_PMID_RE = re.compile(r"\b([1-9][0-9]{6,11})\b")
USER_AGENT = "biotech-source-verifier/0.1 (mailto:example@example.com)"


@dataclass
class Verification:
    input: str
    doi: str | None = None
    pmid: str | None = None
    status: str = "unresolved"
    title: str | None = None
    authors: str | None = None
    year: str | None = None
    source: str | None = None
    url: str | None = None
    notes: str | None = None


def read_lines(path: str | None) -> list[str]:
    if path in (None, "-"):
        return [line.strip() for line in sys.stdin if line.strip()]
    return [line.strip() for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]


def request_json(url: str) -> dict:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=20) as response:
        return json.loads(response.read().decode("utf-8"))


def first_author_list(items: Iterable[dict], limit: int = 6) -> str | None:
    names = []
    for item in items:
        family = item.get("family") or item.get("name")
        given = item.get("given")
        if family and given:
            names.append(f"{family} {given[:1]}.")
        elif family:
            names.append(str(family))
        if len(names) >= limit:
            break
    if not names:
        return None
    return ", ".join(names)


def year_from_crossref(message: dict) -> str | None:
    for key in ("published-print", "published-online", "published", "created"):
        date_parts = message.get(key, {}).get("date-parts")
        if date_parts and date_parts[0]:
            return str(date_parts[0][0])
    return None


def verify_doi(doi: str, original: str) -> Verification:
    clean = doi.rstrip(".,;)")
    result = Verification(input=original, doi=clean)
    url = "https://api.crossref.org/works/" + urllib.parse.quote(clean, safe="")
    try:
        data = request_json(url)
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        result.notes = f"Crossref lookup failed: {exc}"
        return result

    message = data.get("message", {})
    title = message.get("title") or []
    journal = message.get("container-title") or []
    result.status = "verified"
    result.title = title[0] if title else None
    result.authors = first_author_list(message.get("author", []))
    result.year = year_from_crossref(message)
    result.source = journal[0] if journal else message.get("publisher")
    result.url = message.get("URL") or f"https://doi.org/{clean}"
    return result


def verify_pmid(pmid: str, original: str) -> Verification:
    result = Verification(input=original, pmid=pmid)
    query = urllib.parse.urlencode({"db": "pubmed", "id": pmid, "retmode": "json"})
    url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?" + query
    try:
        data = request_json(url)
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        result.notes = f"PubMed lookup failed: {exc}"
        return result

    item = data.get("result", {}).get(pmid, {})
    if not item:
        result.notes = "PubMed returned no record"
        return result

    result.status = "verified"
    result.title = item.get("title")
    result.source = item.get("fulljournalname") or item.get("source")
    result.year = (item.get("pubdate") or "")[:4] or None
    authors = item.get("authors") or []
    result.authors = first_author_list(authors)
    article_ids = item.get("articleids") or []
    for article_id in article_ids:
        if article_id.get("idtype") == "doi":
            result.doi = article_id.get("value")
            break
    result.url = f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"
    return result


def verify_line(line: str, allow_bare_pmid: bool = False) -> Verification:
    doi_match = DOI_RE.search(line)
    if doi_match:
        return verify_doi(doi_match.group(1), line)

    pmid_match = PMID_RE.search(line)
    if pmid_match:
        return verify_pmid(pmid_match.group(1), line)

    if allow_bare_pmid:
        bare_match = BARE_PMID_RE.search(line)
        if bare_match:
            return verify_pmid(bare_match.group(1), line)

    return Verification(input=line, notes="No DOI or PMID found")


def format_markdown(results: list[Verification]) -> str:
    rows = [
        "| Status | Title | Authors | Year | Source | DOI | PMID | URL | Notes |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for item in results:
        rows.append(
            "| {status} | {title} | {authors} | {year} | {source} | {doi} | {pmid} | {url} | {notes} |".format(
                status=item.status,
                title=item.title or "",
                authors=item.authors or "",
                year=item.year or "",
                source=item.source or "",
                doi=item.doi or "",
                pmid=item.pmid or "",
                url=item.url or "",
                notes=(item.notes or "").replace("|", "\\|"),
            )
        )
    return "\n".join(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", help="Text file with one reference per line. Use '-' or omit for stdin.")
    parser.add_argument("--format", choices=["json", "markdown"], default="json")
    parser.add_argument("--allow-bare-pmid", action="store_true", help="Treat bare 7-12 digit numbers as possible PMIDs.")
    args = parser.parse_args()

    lines = read_lines(args.input)
    results = [verify_line(line, allow_bare_pmid=args.allow_bare_pmid) for line in lines]

    if args.format == "markdown":
        print(format_markdown(results))
    else:
        print(json.dumps([asdict(item) for item in results], indent=2, ensure_ascii=False))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

