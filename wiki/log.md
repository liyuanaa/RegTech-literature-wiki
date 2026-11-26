# Wiki Log

Append-only log of all wiki operations.

## Format

```
## [YYYY-MM-DD] ingest | Author et al. (Year) — Short Title
## [YYYY-MM-DD] synthesis | Synthesis Title
## [YYYY-MM-DD] lint | Full lint pass — N issues found, N fixed
## [YYYY-MM-DD] query | Query title (saved to wiki/synthesis/...)
```

---

*Log entries appear below as the wiki grows.*

## [2026-07-11] lint | Full lint pass — 1 issue found (log.md orphan, expected), 0 fixed; APA references added to 24 pages
- py_compile scripts/*.py: PASS
- validate_frontmatter wiki: PASS
- check_orphans wiki: 1 orphan (wiki/log.md — expected utility file, no action)
- export_metadata: PASS
- APA reference sections added to all 24 synthesis/concept/debate/mechanism/measure/method pages via scripts/add_apa_references.py
- Citation database: 37 papers indexed (scripts/citation_data.json — hardcoded, authoritative)
- Search index rebuilt: web/public/wiki-index.json (26 pages)
- Deployed to https://liyuanaa.github.io/RegTech-literature-wiki/ via git push → GitHub Actions

## [2026-07-07] wiki-build | 2 rounds, 24 synthesis pages
- Workspace: agent_tasks/wikipedia-rewrite_202607071817/
- New papers converted: 34 (raw_pdfs/ → raw_markdown/papers/)
- Source pages added: none (Phase 2 skipped; synthesis pages trace directly to raw_markdown/)
- Synthesis pages created (Round 1, 16): concepts/edgar-system, concepts/information-dissemination-technologies, concepts/oam-officially-appointed-mechanisms, concepts/regtech-regulatory-technology, concepts/stock-price-crash-risk, mechanisms/information-processing-cost-reduction, mechanisms/information-asymmetry-reduction, mechanisms/regulatory-oversight-enhancement, mechanisms/disclosure-behavior-change, debates/real-effects-of-information-technology, debates/regtech-costs-versus-benefits, debates/intended-versus-unintended-consequences, synthesis/edgar-literature-landscape, synthesis/china-regtech-ecosystem, synthesis/regtech-and-capital-market-outcomes, synthesis/regtech-and-firm-behavior
- Synthesis pages created (Round 2, 8): methods/staggered-difference-in-differences, methods/event-study-methodology, methods/cross-sectional-heterogeneity-and-channel-analysis, measures/stock-price-crash-risk-measures, measures/cost-of-capital-measures, measures/market-liquidity-measures, measures/information-production-measures, measures/regtech-intensity-and-adoption-measures
- Frontier axis: CEDS (Centralized Electronic Disclosure Systems) — EDGAR (US) / OAMs (EU) / China (SOSS·ICPRS·SASAC); applied to 5 R1 pages, none in R2
- Unresolved (capped after revise): none
- Lint: check_links clean (0 broken links in the 24 pages), validate_frontmatter passed, check_orphans clean (only pre-existing log.md + synthesis/overview.md stub)

## [2026-11-27] wiki-build | 1 round, source page creation
- Workspace: agent_tasks/wikipedia-rewrite_202611270004/
- Purpose: Create missing source pages to enable Browse functionality
- New papers converted: 0 (all 37 already converted to raw_markdown/papers/)
- Source pages added: 36 (bringing total to 37)
  - Processed in 5 batches of 8+8+8+8+4 papers
  - All papers now have bibliographic source pages in wiki/sources/
- Synthesis pages: none updated (1-round build, source-page focus)
- Search index rebuilt: web/public/wiki-index.json (62 pages: 26 synthesis + 36 sources + 1 existing source)
- Lint: py_compile PASS, validate_frontmatter PASS, check_orphans: 5 source orphans (not linked from synthesis pages yet)
- Architecture: Restored full 3-layer structure (raw_pdfs → raw_markdown → wiki/sources → synthesis)

