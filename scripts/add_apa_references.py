#!/usr/bin/env python3
"""
add_apa_references.py
---------------------
Reads each wiki page's `papers:` frontmatter list and wikilink citations,
builds APA-format entries from raw-markdown headers and source-page
frontmatter, then appends (or replaces) a ## References section at the
bottom of each wiki page.

Usage:
    python scripts/add_apa_references.py [--dry-run]
"""

import argparse
import glob
import json
import os
import re
import sys
import yaml

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIKI_DIR = os.path.join(PROJECT_ROOT, "wiki")
RAW_MD_DIR = os.path.join(PROJECT_ROOT, "raw_markdown", "papers")
SOURCES_DIR = os.path.join(WIKI_DIR, "sources")
CITATION_DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "citation_data.json")

# ── helpers ───────────────────────────────────────────────────────────────────

def clean(text: str) -> str:
    """Collapse runs of whitespace, strip non-printable chars."""
    text = re.sub(r'[\x00-\x08\x0b-\x1f]', ' ', text)
    return re.sub(r'\s+', ' ', text).strip()


_PRESERVE_WORDS = frozenset([
    # Acronyms & product names
    "EDGAR", "SEC", "XBRL", "OAM", "OAMs", "SASAC", "ICPRS", "SOSS",
    "RegTech", "FinTech", "AI", "ERP", "BM25",
    # Geographic proper nouns
    "United", "States", "China", "Chinese", "European", "Union", "U.S.",
    "American", "British", "UK", "EU",
    # Other capitalised nouns
    "EDGAR's", "SEC's",
])


def sentence_case(title: str) -> str:
    """
    Convert a title to APA sentence case:
    - lowercase everything except the first word and words after a colon
    - preserve all-caps acronyms (EDGAR, SEC, etc.)
    - preserve words in the _PRESERVE_WORDS set
    - preserve words that are followed by "'s" and start with a capital
    """
    if not title:
        return title

    # Split on colon + space (keep the separator)
    parts = re.split(r'(:\s+)', title)
    result = []
    for part in parts:
        if re.match(r':\s+', part):
            result.append(part)
            continue
        words = part.split()
        out = []
        for j, w in enumerate(words):
            # Strip leading/trailing punctuation for classification
            core = w.strip('.,;!?()[]')
            if j == 0:
                # Capitalize first letter, keep rest as-is if preserved
                if core.upper() == core and len(core) >= 2:
                    out.append(w)          # all-caps acronym
                elif core in _PRESERVE_WORDS:
                    out.append(w)
                else:
                    out.append(w[0].upper() + w[1:] if w else w)
            else:
                if core.upper() == core and len(core) >= 2:
                    out.append(w)          # all-caps acronym like EDGAR
                elif core in _PRESERVE_WORDS:
                    out.append(w)
                else:
                    out.append(w.lower())
        result.append(' '.join(out))
    return ''.join(result)


def format_authors_apa(authors):
    """
    Convert a list of author strings to APA format.
    Handles "First Last", "Last, First", "F. Last", etc.
    """
    if not authors:
        return ""

    formatted = []
    for auth in authors:
        auth = clean(auth)
        if not auth:
            continue
        # "Last, First M." form already
        if ',' in auth:
            parts = [p.strip() for p in auth.split(',', 1)]
            last = parts[0]
            first_rest = parts[1] if len(parts) > 1 else ''
            initials = ' '.join(
                p[0].upper() + '.' for p in first_rest.split() if p
            )
            formatted.append(f"{last}, {initials}" if initials else last)
        else:
            # "First Middle Last" or "F. Last" or "Last"
            tokens = auth.split()
            if len(tokens) == 1:
                formatted.append(tokens[0])
            else:
                last = tokens[-1]
                first_parts = tokens[:-1]
                initials = ' '.join(
                    t[0].upper() + '.' for t in first_parts if t
                )
                formatted.append(f"{last}, {initials}" if initials else last)

    if not formatted:
        return ""
    if len(formatted) == 1:
        return formatted[0]
    return ', '.join(formatted[:-1]) + ', & ' + formatted[-1]


# ── per-paper bibliography extraction ─────────────────────────────────────────

def _extract_from_source_page(slug: str) -> dict | None:
    """Try wiki/sources/<slug>.md frontmatter for clean metadata."""
    path = os.path.join(SOURCES_DIR, f"{slug}.md")
    if not os.path.isfile(path):
        return None
    with open(path, encoding='utf-8') as f:
        content = f.read()
    m = re.match(r'^---\n(.*?)\n---', content, re.DOTALL)
    if not m:
        return None
    try:
        fm = yaml.safe_load(m.group(1))
    except Exception:
        return None
    if not fm:
        return None
    return {
        'title': fm.get('title', ''),
        'authors': fm.get('authors', []),
        'year': str(fm.get('year', '')),
        'journal': '',
        'volume': '',
        'issue': '',
        'pages': '',
        'doi': '',
        'url': '',
        'type': 'journal',
    }


_KNOWN_JOURNALS = [
    "Journal of Financial Economics",
    "Journal of Accounting Research",
    "The Accounting Review",
    "Review of Financial Studies",
    "Journal of Finance",
    "Management Science",
    "Review of Accounting Studies",
    "Contemporary Accounting Research",
    "Journal of Accounting and Economics",
    "International Review of Financial Analysis",
    "China Finance Review International",
    "Pacific-Basin Finance Journal",
    "Journal of Corporate Finance",
    "Financial Management",
    "Journal of Financial and Quantitative Analysis",
    "Accounting Horizons",
    "Journal of Business Research",
    "Finance Research Letters",
    "Emerging Markets Review",
    "Journal of Financial Intermediation",
    "Journal of Banking & Finance",
    "Journal of Banking and Finance",
    "Economic Modelling",
    "British Journal of Management",
]

_JOURNAL_ABBREVS = {
    "JournalofFinancialEconomics": "Journal of Financial Economics",
    "JournalofAccountingResearch": "Journal of Accounting Research",
    "TheAccountingReview": "The Accounting Review",
    "ReviewofFinancialStudies": "Review of Financial Studies",
    "ManagementScience": "Management Science",
    "ReviewofAccountingStudies": "Review of Accounting Studies",
    "ContemporaryAccountingResearch": "Contemporary Accounting Research",
    "JournalofAccountingandEconomics": "Journal of Accounting and Economics",
    "InternationalReviewofFinancialAnalysis": "International Review of Financial Analysis",
    "ChinaFinanceReviewInternational": "China Finance Review International",
    "Pacific-BasinFinanceJournal": "Pacific-Basin Finance Journal",
    "JournalofCorporateFinance": "Journal of Corporate Finance",
    "JournalofBankingFinance": "Journal of Banking & Finance",
    "JournalofBanking&Finance": "Journal of Banking & Finance",
    "FinanceResearchLetters": "Finance Research Letters",
}


def _extract_from_raw_markdown(slug: str) -> dict:
    """Parse the first ~120 lines of a raw-markdown paper to get bib metadata."""
    path = os.path.join(RAW_MD_DIR, f"{slug}.md")
    meta = {
        'title': '', 'authors': [], 'year': '', 'journal': '',
        'volume': '', 'issue': '', 'pages': '', 'doi': '', 'url': '',
        'type': 'journal',
    }
    if not os.path.isfile(path):
        return meta

    with open(path, encoding='utf-8') as f:
        raw_lines = [f.readline() for _ in range(150)]
    lines = [clean(l) for l in raw_lines if l.strip()]

    full_head = ' '.join(lines[:80])

    # ── DOI ──────────────────────────────────────────────────────────────────
    doi_m = re.search(r'DOI[:\s]+([^\s,;\n]+)', full_head, re.I)
    if doi_m:
        meta['doi'] = doi_m.group(1).strip('.')

    # ── SSRN / URL ───────────────────────────────────────────────────────────
    url_m = re.search(r'https?://[^\s]+', full_head)
    if url_m:
        meta['url'] = url_m.group(0)

    # ── Journal name ─────────────────────────────────────────────────────────
    # try known journals as substrings (case-insensitive)
    for j in _KNOWN_JOURNALS:
        if j.lower() in full_head.lower():
            meta['journal'] = j
            break

    # try compact no-space variants
    if not meta['journal']:
        compact = re.sub(r'\s+', '', full_head)
        for abbrev, full in _JOURNAL_ABBREVS.items():
            if abbrev.lower() in compact.lower():
                meta['journal'] = full
                break

    # ── Volume / Issue / Year from Elsevier-style "Journal Name Vol(Year)ID" ─
    # e.g. "Journal of Financial Economics 154 (2024) 103792"
    vol_year_m = re.search(
        r'(\d{2,4})\s*\((\d{4})\)\s*(\d+)', full_head
    )
    if vol_year_m:
        meta['volume'] = vol_year_m.group(1)
        meta['year'] = vol_year_m.group(2)
        meta['pages'] = vol_year_m.group(3)  # article number

    # e.g. "Vol. 61 No. 5 December 2023"
    jar_m = re.search(r'Vol\.\s*(\d+)\s*No\.\s*(\d+)[^0-9]*(\d{4})', full_head, re.I)
    if jar_m:
        meta['volume'] = jar_m.group(1)
        meta['issue'] = jar_m.group(2)
        if not meta['year']:
            meta['year'] = jar_m.group(3)

    # standalone 4-digit year
    if not meta['year']:
        years = re.findall(r'\b(20\d{2}|19\d{2})\b', full_head)
        if years:
            meta['year'] = years[0]

    # ── Title ────────────────────────────────────────────────────────────────
    # lines 0–6 that are not journal/doi lines
    title_candidates = []
    for ln in lines[:10]:
        # skip if it's a journal line, DOI, affiliation, or short
        if len(ln) < 10:
            continue
        if re.search(r'DOI|ISSN|http|@|university|school|college|abstract|received|accepted',
                     ln, re.I):
            continue
        if re.match(r'Vol\.|JEL|[A-Z]\d{2}', ln):
            continue
        # skip lines that are purely journal/date
        if meta['journal'] and meta['journal'].lower() in ln.lower():
            continue
        title_candidates.append(ln)
    if title_candidates:
        # Take the longest candidate as the most likely title
        meta['title'] = max(title_candidates, key=len)

    # ── Authors ──────────────────────────────────────────────────────────────
    # Lines 1–15 that look like name lists: comma/and-separated words with caps
    author_candidates = []
    for ln in lines[1:20]:
        if not ln:
            continue
        # Skip abstract, JEL, affiliations, long sentences
        if len(ln) > 200:
            continue
        if re.search(r'abstract|introduction|keywords|jel|classification|@',
                     ln, re.I):
            continue
        # Must contain at least one name-like token
        name_like = re.findall(r'\b[A-Z][a-z]+\b', ln)
        if len(name_like) >= 2:
            # Prefer lines with known connectors
            if re.search(r'\b(and|&)\b', ln, re.I) or ',' in ln:
                author_candidates.append(ln)
    if author_candidates:
        raw_authors_line = author_candidates[0]
        # Split on comma/and/&/;
        parts = re.split(r',|\band\b|&|;', raw_authors_line, flags=re.I)
        authors = []
        for p in parts:
            p = clean(p)
            # Strip affiliation markers (superscript digits, *, †, ‡, §, a-z)
            p = re.sub(r'[∗†‡§∗\*,a-z]{1,3}$', '', p).strip()
            p = re.sub(r'^[∗†‡§\*,a-z]{1,3}', '', p).strip()
            if len(p.split()) >= 1 and len(p) < 60:
                authors.append(p)
        if authors:
            meta['authors'] = authors

    # ── Year from slug fallback ───────────────────────────────────────────────
    if not meta['year']:
        yr_m = re.search(r'[-_](20\d{2}|19\d{2})[-_]', slug)
        if yr_m:
            meta['year'] = yr_m.group(1)

    # ── Title from slug fallback ──────────────────────────────────────────────
    if not meta['title']:
        parts = re.split(r'[-_]', slug)
        # Remove leading author token(s) and year
        start = 0
        for i, p in enumerate(parts):
            if re.match(r'^(20|19)\d{2}$', p):
                start = i + 1
                break
        title_parts = parts[start:]
        meta['title'] = ' '.join(title_parts).title()

    # ── Authors from slug fallback ────────────────────────────────────────────
    if not meta['authors']:
        # First token before the year
        first = slug.split('-')[0]
        meta['authors'] = [first.capitalize()]

    return meta


def _load_hardcoded_citations() -> dict:
    """Load manually curated citation data from citation_data.json."""
    if os.path.isfile(CITATION_DATA_FILE):
        with open(CITATION_DATA_FILE, encoding='utf-8') as f:
            return json.load(f)
    return {}


def build_citation_db() -> dict[str, dict]:
    """Build {slug -> bib_dict} for all papers.

    Priority: hardcoded JSON > source-page frontmatter > raw-markdown extraction.
    """
    hardcoded = _load_hardcoded_citations()
    db = {}
    for path in glob.glob(os.path.join(RAW_MD_DIR, "*.md")):
        slug = os.path.splitext(os.path.basename(path))[0]
        if slug in hardcoded:
            db[slug] = hardcoded[slug]
            continue
        meta = _extract_from_source_page(slug)
        if meta is None:
            meta = _extract_from_raw_markdown(slug)
        db[slug] = meta
    # Also include any hardcoded slugs that don't have a raw-markdown file
    for slug, meta in hardcoded.items():
        if slug not in db:
            db[slug] = meta
    return db


def format_apa(slug: str, meta: dict) -> str:
    """Return a single APA-formatted reference string."""
    # Use authors_raw if present (e.g. "Liao et al.")
    authors_raw = meta.get('authors_raw', '')
    if authors_raw:
        authors_str = authors_raw
    else:
        authors_str = format_authors_apa(meta.get('authors', []))

    year = meta.get('year', 'n.d.')
    title = meta.get('title', slug.replace('-', ' ').title())
    journal = meta.get('journal', '')
    volume = meta.get('volume', '')
    issue = meta.get('issue', '')
    pages = meta.get('pages', '')
    doi = meta.get('doi', '')
    url = meta.get('url', '')

    title_sc = sentence_case(title)
    # Avoid double end-punctuation: if title already ends with ? or ! don't add .
    title_ends_with_punct = title_sc.rstrip().endswith(('?', '!'))

    # Base: Author(s) (Year). Title.
    ref = f"{authors_str} ({year}). {title_sc}"
    if not title_ends_with_punct:
        ref += "."

    if journal:
        ref += f" *{journal}*"
        if volume:
            ref += f", *{volume}*"
            if issue:
                ref += f"({issue})"
        if pages:
            ref += f", {pages}"
        ref += "."

    if doi:
        doi_clean = doi.lstrip('https://doi.org/').lstrip('http://dx.doi.org/')
        ref += f" https://doi.org/{doi_clean}"
    elif url and ('ssrn' in url.lower() or 'doi.org' in url.lower()):
        ref += f" {url}"

    return ref


# ── wiki-page processing ──────────────────────────────────────────────────────

WIKI_PAGE_PATTERNS = [
    # paths that are wiki cross-links, not paper slugs
    r'^(concepts|debates|mechanisms|measures|methods|synthesis|sources|wiki|raw_markdown|_index|log)/',
]


def is_paper_slug(slug: str, db: dict) -> bool:
    """True if slug corresponds to an actual paper in the citation DB."""
    if slug in db:
        return True
    # Some slugs in wikilinks omit the directory prefix
    return False


def extract_paper_slugs_from_page(content: str, db: dict) -> list[str]:
    """
    Extract ordered-unique list of paper slugs cited in a wiki page,
    from both `papers:` frontmatter and [[wikilinks]] in the body.
    """
    seen = {}  # slug -> order

    # 1. frontmatter `papers:` list (most reliable)
    fm_m = re.match(r'^---\n(.*?)\n---', content, re.DOTALL)
    if fm_m:
        try:
            fm = yaml.safe_load(fm_m.group(1))
            if fm and isinstance(fm.get('papers'), list):
                for p in fm['papers']:
                    if is_paper_slug(p, db) and p not in seen:
                        seen[p] = len(seen)
        except Exception:
            pass

    # 2. inline [[slug]] wikilinks that are paper slugs (no / in them)
    for link in re.findall(r'\[\[([^\]/|]+)(?:[|/][^\]]*)?\]\]', content):
        link = link.strip()
        if '/' not in link and is_paper_slug(link, db) and link not in seen:
            seen[link] = len(seen)

    return sorted(seen, key=lambda s: seen[s])


REFERENCES_HEADER = "## References"
REFERENCES_MARKER = "<!-- apa-references -->"


def add_references_to_page(path: str, db: dict, dry_run: bool) -> bool:
    """
    Read a wiki page, build an APA reference list for its cited papers,
    and write back with a ## References section at the bottom (before ## Cross-links
    if that section exists, otherwise at the very end).
    Returns True if the file was (or would be) modified.
    """
    with open(path, encoding='utf-8') as f:
        content = f.read()

    # Skip template / schema / _index / log files
    basename = os.path.basename(path)
    if basename in ('_index.md', 'log.md'):
        return False
    parent = os.path.basename(os.path.dirname(path))
    if parent in ('schema', 'templates'):
        return False

    # Check it's a real wiki page (has frontmatter)
    if not content.startswith('---'):
        return False

    slugs = extract_paper_slugs_from_page(content, db)
    if not slugs:
        return False

    # Build reference entries
    entries = []
    for slug in slugs:
        meta = db.get(slug)
        if meta:
            entries.append(format_apa(slug, meta))

    if not entries:
        return False

    ref_block = f"\n{REFERENCES_HEADER}\n{REFERENCES_MARKER}\n\n"
    for i, entry in enumerate(entries, 1):
        ref_block += f"{i}. {entry}\n"

    # Remove existing references block if present
    new_content = re.sub(
        rf'\n{re.escape(REFERENCES_HEADER)}\n{re.escape(REFERENCES_MARKER)}.*',
        '',
        content,
        flags=re.DOTALL,
    )

    # Insert before ## Cross-links if it exists, otherwise append
    crosslinks_m = re.search(r'\n## Cross[-‑]?links\b', new_content, re.I)
    if crosslinks_m:
        pos = crosslinks_m.start()
        new_content = new_content[:pos] + ref_block + new_content[pos:]
    else:
        new_content = new_content.rstrip() + '\n' + ref_block

    if new_content == content:
        return False

    if not dry_run:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(new_content)
    return True


def main():
    parser = argparse.ArgumentParser(description="Add APA references to wiki pages.")
    parser.add_argument('--dry-run', action='store_true',
                        help="Print what would change without writing files.")
    args = parser.parse_args()

    print("Building citation database from raw_markdown/papers/ …")
    db = build_citation_db()
    print(f"  {len(db)} papers indexed.")

    # Process all wiki pages
    all_pages = glob.glob(os.path.join(WIKI_DIR, "**/*.md"), recursive=True)
    modified = []
    skipped = []

    for path in sorted(all_pages):
        rel = os.path.relpath(path, WIKI_DIR)
        changed = add_references_to_page(path, db, dry_run=args.dry_run)
        if changed:
            modified.append(rel)
            status = "[DRY RUN] would update" if args.dry_run else "updated"
            print(f"  {status}: {rel}")
        else:
            skipped.append(rel)

    print(f"\nDone. {len(modified)} page(s) {'would be ' if args.dry_run else ''}updated, "
          f"{len(skipped)} skipped.")


if __name__ == "__main__":
    main()
