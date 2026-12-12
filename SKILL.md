---
name: 3c-digital-competitor-analysis
description: >-
  Analyze 3C and consumer-electronics competitors for product planning, pricing,
  listing optimization, and local GTM/market-entry decisions. Use for 3C/数码竞品分析,
  competitor specs & pricing matrices (竞品矩阵/价格带), traceable sales & lifecycle
  research, customer review mining & dual-polarity word clouds (评论挖掘/词云),
  battle cards, positioning/selling-point pillars, and launch/KOL strategy across
  Amazon, EU/APAC/India ecommerce, China platforms (JD/Tmall/Taobao/PDD/Douyin),
  and social/forum feedback.
---

# 3C Digital Competitor Analysis

Turn 3C and consumer-electronics competitor evidence into decision-ready analysis for product definition, pricing, listing conversion, and local market entry. Works for power banks, chargers, cables, hubs/docks, Bluetooth speakers, earbuds/headphones, phone accessories, and small smart hardware.

## Core Invariants

1. **Comparable Matrix First**: Normalize all competitors into one field set and comparable units (g, mm, Wh, W, hours, IP rating, Bluetooth version) before drawing conclusions.
2. **Facts vs Inference vs Advice**: Separate observed facts, estimates, recommendations, and unverified assumptions. Every volatile figure (price, sales, rank, rating) carries marketplace, country, collection date, unit, and source grade.
3. **Never Fabricate Precision**: Do not invent market size, share, monthly sales, negative-review rates, or budget splits. Never relabel ranks, review counts, site visitors, followers, or creator audiences as actual sales or buyer demographics.
4. **Specs -> User Value -> Decision**: Do not stop at generic SWOT or raw spec tables. Translate technical parameters (e.g., DSP, Qi2, GaN, IP67) into felt user benefits, cost/compliance trade-offs, and concrete product/listing/channel actions.
5. **Acquisition Order**: Follow `references/data-acquisition-fallback.md` per data scope: **autonomous noncommercial collection -> mandatory user-assisted login/verification -> commercial API fallback**. Existing keys or trial credits do not silently bypass login assistance unless the user explicitly sets an API-first preference for the current task during Intake.
6. **Audited Review Intelligence**: Never treat displayed rating totals, search snippets, or platform AI summaries as review records. Normalize, deduplicate, audit with `scripts/audit_review_corpus.py`, and code literal original-language phrases before building word clouds. Keep ecommerce buyers, firsthand social experiences, and discussion comments in separate denominators; separate storefront country from explicit review-origin country.
7. **Result-Only Final Reports**: Follow `references/report-editorial-standard.md`. Deliver one clean final report in `<project>/delivery/` (results, comparisons, compact source/scope notes, and material decision conditions). Keep raw exports, attempt ledgers, login records, review audits, coding tables, and gap/collection plans in `<project>/work/`.
8. **Global Method, Local Adapters**: Preserve market-specific compliance, plug/charging standards, warranty/spare-parts rules, and platform roles (search conversion vs content commerce vs official mall trust).

## Unified Evidence Ladder

| Grade | Meaning | Examples | Allowed Usage |
|---|---|---|---|
| **A1** | First-party transactional / authorized account data | Seller/vendor export, POS, authorized SP-API insights | Observed actuals within account scope |
| **A2** | Directly observed public marketplace/official facts | Official spec sheet, live Listing price/specs, public review page, period-defined platform sold records | Observed snapshot (state date & scope) |
| **B1** | Licensed retail panel or documented commercial data API | NIQ/GfK, Circana, Nint, documented review/product APIs | Provider-labeled estimate or third-party corpus |
| **B2** | Rank/listing estimator or validated scraper | Amazon BSR sales model, Keepa history, Jungle Scout, SellerSprite, validated community scraper | Low/base/high range or directional sample; never actual sales |
| **C** | Public demand proxy or qualitative community sample | BSR rank, review velocity, stock state, search trends, forum/social threads | Proxy index or qualitative evidence only |
| **D** | Unsourced, stale, copied, or AI-summarized claims | Undated screenshots, platform AI review summaries, unsourced blogs | Discovery only; exclude from conclusions |

When sources conflict, prefer newer official/platform A-grade data for specs and price, and audited user/community feedback for real-world quality issues.

## Task Routing (Progressive Disclosure)

Load **only** the references required by the user's task to keep context focused:

| Task Type | Load First | Load If Needed |
|---|---|---|
| **Quick SKU / Matrix Scan** | `references/field-taxonomy.md`, `references/report-editorial-standard.md` | `references/output-templates.md` |
| **Competitor Battle Card / Memo** | `references/output-templates.md`, `references/report-editorial-standard.md` | `references/strategy-frameworks.md` |
| **Review Mining & Word Clouds** | `references/review-collection-source-routing.md`, `references/review-intelligence-standard.md`, `references/bundled-review-adapters.md` | `references/china-review-collection-playbook.md` (CN) or `references/overseas-review-collection-playbook.md` (Overseas) |
| **Live Sales, Pricing & Lifecycle** | `references/demand-lifecycle-marketing-method.md`, `references/ecommerce-search-sales-tool-routing.md` | `references/data-acquisition-fallback.md` |
| **Full Market-Entry / HTML Report** | `references/market-entry-method.md`, `references/report-production-standard.md`, `references/report-editorial-standard.md`, `references/output-templates.md` | `references/strategy-frameworks.md`, `references/review-intelligence-standard.md`, `references/field-taxonomy.md` |
| **Missing Data / Login / Paid API** | `references/data-acquisition-fallback.md` | `references/ecommerce-search-sales-tool-routing.md` |

## Core Workflow

1. **Intake**: Identify category, target market, platforms, own-product context, and decision goal. Inspect provided files first; ask only for missing critical context (and if paid API keys are already configured, confirm whether to use the default login-first order or authorized API-first mode).
2. **Normalize & Collect**:
   - Inspect provided `.xlsx`/`.csv`/`.tsv` files with `scripts/inspect_3c_matrix.py` and map fields using `references/field-taxonomy.md`.
   - For missing live data, follow `references/data-acquisition-fallback.md` and `references/ecommerce-search-sales-tool-routing.md`. Prefer one primary sales estimator per channel; use a second only as a sensitivity check.
3. **Analyze Market, Matrix & Strategy**:
   - Build the market lens (channel roles, concentration, compliance/service requirements) and normalized competitor matrix.
   - For strategic positioning or GTM tasks, run STP (target needs & competitor scope) and 4P consistency checks via `references/strategy-frameworks.md`; choose at most one primary journey framework (AISAS / 5A / AIPL) and apply GROW 2.0 / FAST / AARRR only when data supports them.
   - Define 2–4 selling-point pillars (`user pain point -> competitor gap -> own advantage -> channel-ready proof`) and test price feasibility against four anchors (direct, premium, cheaper value, white-label floor).
4. **Audit & Synthesize Reviews**:
   - Collect original records using `scripts/browser_review_capture.js` or authorized exports, normalize with `scripts/normalize_review_export.py`, and audit with `scripts/audit_review_corpus.py`.
   - If `usable_n >= 20` and the corpus passes `word_cloud_gate`, code literal phrases, compute frequencies/aspects with `scripts/build_review_terms.py`, and render dual-polarity clouds + evidence tables with `scripts/render_wordcloud_html.py`.
   - If `usable_n < 20`, do not generate statistical clouds; keep only useful small-sample verbatim observations or omit the unsupported section.
5. **Deliver Final Report**:
   - Use the **Four-Chapter Report Layout** (Cover -> Contents -> Ch.1 Market Overview -> Ch.2 Category & Competitors [with standalone Review Intelligence section when `usable_n >= 20`] -> Ch.3 Product Selling Points & Differentiation -> Ch.4 Market Entry Strategy -> Closing Decision) for full reports; use compact templates for scans/memos/battle cards.
   - Apply `references/report-editorial-standard.md` checklist before delivery: remove process logs, failure narratives, gap worksheets, empty placeholders, formulaic contrasts, and repeated summaries from `delivery/`.

## Scripts Quick Reference

All scripts use Python 3 standard library (`inspect_3c_matrix.py` uses optional `openpyxl` only for `.xlsx`).

```bash
# 1. Inspect competitor spreadsheets (supports multi-sheet .xlsx, .csv, .tsv; auto-detects row/column layout)
python scripts/inspect_3c_matrix.py path/to/competitors.xlsx --out work/matrix.json

# 2. Browser page capture (pass scripts/browser_review_capture.js to browser evaluate API; see references/bundled-review-adapters.md)

# 3. Normalize raw exports (supports Amazon/Taobao/XHS/JSON-LD/YouTube/Reddit/Discourse)
python scripts/normalize_review_export.py work/raw-batches.json --metadata work/verified-metadata.json --deduplicate --out work/normalized.jsonl

# 4. Audit corpus completeness, duplicates, coverage, and word-cloud gate
python scripts/audit_review_corpus.py work/normalized.jsonl --displayed-total 1250 --denominator-comparable --stop-reason source_cap --out work/review-audit.json

# 5. Count explicitly coded original-language phrases, aspect summaries, and balanced multi-SKU shares
python scripts/build_review_terms.py work/normalized.jsonl --codes work/coded-terms.json --stop-reason source_cap --out work/wordcloud-data.json

# 6. Deterministically render responsive, print-friendly dual-polarity HTML word clouds + evidence tables
python scripts/render_wordcloud_html.py work/wordcloud-data.json --translations work/translations.json --period "2026-01~2026-10" --out work/wordclouds.html
```

Reference layout example: `examples/japan-5000mah-magnetic-powerbank-analysis.html` demonstrates the clean four-chapter HTML structure and dual-polarity word cloud presentation (use for layout reference only, not live market data).
