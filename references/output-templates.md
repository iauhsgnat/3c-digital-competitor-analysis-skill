# 3C Competitor Output Templates

Use these templates to keep deliverables consistent and useful for product, ecommerce, and marketing decisions.

## Executive Summary

```markdown
# [Category] Competitor Analysis - [Market/Platform]

Generated: [date]
Scope: [category, country, marketplace, source files/URLs]

## Bottom Line
[3-5 sentences: what the market rewards, where the opportunity is, and what the product team should do.]

## Key Findings
1. [Finding] - Evidence: [source/field]
2. [Finding] - Evidence: [source/field]
3. [Finding] - Evidence: [source/field]

## Recommended Product Direction
- Target price band:
- Must-have specs:
- Differentiating specs/claims:
- Features to avoid or de-prioritize:
- Evidence still needed:
```

## Competitor Matrix

Use columns as products and rows as standardized fields when the input uses that structure. For dense analysis, also create a normalized row-per-product table.

Required sections:
- Product identity
- Ecommerce traction
- Price and promotion
- Core technical specs
- Physical design
- Feature/claim differentiation
- Compliance/service
- Evidence quality and gaps

## Evidence / Source Map

Use this before major recommendations in a market-entry report.

```markdown
## Evidence / Source Map

| Data Family | Source Type | Source / Scope | Date or Period | Used For | Confidence |
|---|---|---|---|---|---|
| Market size | [research/platform/official] | [source] | [period] | [market attractiveness] | [A/B/C/D] |
| Platform share | [research/platform] | [source] | [period] | [channel strategy] | [A/B/C/D] |
| Competitor specs | [official/listing] | [source] | [date] | [matrix] | [A/B/C/D] |
| Price/sales | [platform public data] | [source] | [date/period] | [price/spec map] | [A/B/C/D] |
| Reviews | [marketplace comments] | [sample scope] | [period] | [pain-point mining] | [A/B/C/D] |
| Compliance | [official/regulatory] | [source] | [date] | [launch readiness] | [A/B/C/D] |
```

Flag any high-impact claim that depends on C/D evidence.

## Market Lens

Use this when the analysis is for a specific country, region, or marketplace launch.

```markdown
## Market Lens - [Country/Region]

Market context:
- Ecommerce/category size:
- Growth rate:
- Online/offline split:
- Customer price sensitivity:
- Platform concentration:

Platform roles:
| Platform | Share/Traffic | Role | Best Use | Watchouts |
|---|---:|---|---|---|
| [platform] | [share] | [search/content/official store/live commerce] | [strategy] | [risk] |

Implication:
[What this means for product definition, price, claims, channel priority, and evidence still needed.]
```

## Price / Spec Map

For each category, map street price against the most decision-relevant spec:
- Power banks: street_price vs capacity, max output, weight, and Qi2/wireless/built-in cable.
- Bluetooth speakers: street_price vs output power, battery life, water resistance, weight, and brand.
- Earbuds/headphones: street_price vs ANC, battery life, codec, water resistance, app features.
- Chargers/hubs: street_price vs output power, port mix, protocol support, size, thermal/certification claims.

Write the interpretation in business language:
- "Premium justified by..."
- "Value gap exists where..."
- "Spec inflation without sales proof..."
- "High sales despite weak spec suggests brand/listing/channel advantage..."

## Sales Evidence And Price-Band Demand

```markdown
## Competitor Sales Evidence

Scope: [country/platform/period/SKU and variant coverage]

| Product | Platform | Period | Observed Units | Estimate Low/Base/High | Method / Provider | Coverage | Confidence |
|---|---|---|---:|---:|---|---|---|

## Price-Band Demand

| Local Price Band | Units Low/Base/High | Revenue Low/Base/High | Unit Share | Representative SKUs | Common Source |
|---|---:|---:|---:|---:|---|

Do not calculate share when rows do not use a common source, period, and SKU/variant basis. Replace unsupported values with `Not available` and a collection plan.
```

## Lifecycle Price-Volume Trend

```markdown
## Lifecycle Trend - [Product]

Window: [start/end], frequency: [daily/weekly/monthly]

| Period | Street Price | Promotion | Observed/Estimated Units Or Demand Index | Review Count/Velocity | Stock/Buy Box | Event |
|---|---:|---|---:|---:|---|---|

Stage: [launch/growth/mature/decline/insufficient history]
Confidence: [high/medium/low]
Evidence: [signals that agree]
Alternative explanation: [promotion, stock-out, seasonality, successor]
```

## Review Intelligence And Word Clouds

Use this as a mandatory standalone section in every complete report when review text or review-topic exports are available. Follow `review-collection-source-routing.md` and `review-intelligence-standard.md`, and run `scripts/audit_review_corpus.py` before analysis. The section should occupy at least 20% of Chapter 2 analytical content.

```markdown
## Review Intelligence

Corpus: [market/platform/products/period/language]
Displayed denominator and unit: [n / text reviews, ratings, or unknown]
Source / endpoint or Skill / raw path: [source / route / path]
Raw / meaningful text / deduplicated usable / coded n: [n / n / n / n]
Pagination / source cap / stop reason: [pages or cursors / cap / reason]
Sampling balance: [per-SKU cap or normalization]
Coverage: [star / sort / time / variant / language-country]
Completeness / named bias: [census_like, broad_stratified, directional, limited, unusable / bias]
Confidence: [high/medium/low]

### Collection And Completeness Audit

| Product/SKU | Source | Displayed Denominator | Raw Rows | Unique Usable | Duplicate Rate | Star/Sort/Time/Variant Coverage | Source Cap | Stop Reason | Completeness | Named Bias |
|---|---|---:|---:|---:|---:|---|---:|---|---|---|

### Positive Purchase-Trigger Word Cloud
[Render 20-35 original-language terms/phrases with font size based on unique-review mention share.]

### Negative Pain-Point Word Cloud
[Render 20-35 original-language terms/phrases with a separate negative scale.]

Cloud caption: n, period, platform, language, completeness, stop reason, named bias, unique-review weighting, stop-word version, synonym dictionary, translation status, and balance method.

### Aspect-Sentiment Matrix

| Aspect | Unique Mentions | Share Of Coded Reviews | Positive | Neutral | Negative | Rating Impact | Main Products |
|---|---:|---:|---:|---:|---:|---:|---|

### Competitor Review Comparison

| Product | Review n | Completeness/Bias | Top Praise | Top Complaints | Distinctive Issue | Severity | Opening For Us |
|---|---:|---|---|---|---|---|---|
| [competitor] | [n] | [label/bias] | [frequency] | [frequency] | [difference] | [high/med/low] | [move] |

### Top-Term Audit

| Original Term/Phrase | Chinese Meaning | Polarity | Unique Reviews | Mention Share | Products | Example Review ID |
|---|---|---|---:|---:|---|---|

### Decision Translation

| Review Evidence | User Need/Risk | Product Requirement | Proof/Test | Listing/Content/Service Action | Owner |
|---|---|---|---|---|---|
```

If `n < 20`, replace the statistical clouds with a visibly labeled `limited keyword signal`; keep the corpus, audit table, and collection plan. If `n >= 20` but the corpus is `limited` because of severe star/sort/page/variant bias, keep the cloud exploratory and show the warning beside it. Never use same-size keyword chips as a substitute for a word cloud when the corpus is sufficient.

## Positioning And Message Priority

```markdown
| Competitor | Exact Official Slogan / Hero Copy | First Three Official Priorities | Repeated Claims | Distinctive Claim | Proof / Caveat |
|---|---|---|---|---|---|

Common messages: [claims shared by most competitors]
Differentiated messages: [claims uniquely or disproportionately owned]
Evidence boundary: official copy shows intended positioning, not independent performance proof.
```

## Audience Demographics

```markdown
| Brand/Product | Population Type | Country/Platform | Period | Male/Female/Unknown | Age Distribution | Source/Model | Confidence |
|---|---|---|---|---|---|---|---|

Never label site visitors, followers, or creator audiences as buyers.
```

## Official Launch Communication Timeline

```markdown
| Relative Day | Date/Time | Brand Account/Channel | Organic/Paid/Earned | Format | Claim Codes | Offer/CTA | URL/Post ID |
|---:|---|---|---|---|---|---|---|

Phase summary:
- Teaser:
- Reveal:
- First sale:
- Sustain/refresh:
- Coverage limitation:
```

## Observed KOL/KOC Content Mix

```markdown
Sample: [market/language/platforms/aliases/date range/n after dedupe]

| Creator Type | Posts | Share Of Posts | Views/Engagement Share | Sponsored/Affiliate Share | Main Content Directions |
|---|---:|---:|---:|---:|---|

Do not infer sponsorship from tone. Keep `unknown disclosure` visible.
```

## Price Feasibility

```markdown
## Price Feasibility - [Target Price]

Position:
- Target price:
- Price band:
- Direct same-price anchors:
- Premium anchor:
- Cheaper value anchor:
- White-label floor:

Value proof:
| Comparison | Why We Win | Why We Might Lose | Message To Test |
|---|---|---|---|
| vs [competitor] | [advantage] | [risk] | [claim] |

Conclusion:
[Feasible / risky / not supported], because [evidence]. State what must be true in product, channel, or messaging for the price to work.
```

## Selling-Point Pillars And Localized Claims

Use 2-4 pillars. Each pillar should connect a user pain point, competitor weakness, own-product advantage, and channel-ready wording.

```markdown
## Selling-Point Pillars

| Pillar | Evidence | User Value | Proof Point | Claim Direction |
|---|---|---|---|---|
| [pillar name] | [review/spec/price evidence] | [plain benefit] | [metric/comparison] | [claim] |

## Localized Claim System

| Scenario | Chinese Claim | Local-Language Claim | Best Channel | Evidence/Risk |
|---|---|---|---|---|
| [scenario] | [claim] | [claim] | [platform/ad/listing/packaging] | [supporting evidence] |
```

Examples of transformation:
- Technical: `DSP chip`
- User-language claim: "sound stays clear at high volume" / local-language equivalent.
- Proof direction: blind test, before/after demo, distortion comparison, or competitor complaint evidence.

## Insight Structure

```markdown
## Insight [N]: [Short claim]

Evidence:
- [Data point 1, source, date, confidence]
- [Data point 2, source, date, confidence]

Interpretation:
[Explain what this means for consumer value, price tolerance, listing conversion, or roadmap.]

Implication:
[Specific action: target spec, price, claim, image, bundle, test, or sourcing question.]

Confidence: [High/Medium/Low]
```

## Battle Card

```markdown
# [Competitor/Product] Battle Card

## At A Glance
- Brand:
- Price:
- Sales/rank:
- Hero specs:
- Hero claims:
- Main customer use case:

## Strengths
- [Strength with evidence]

## Weaknesses / Openings
- [Weakness with evidence]

## How To Compete
- Product:
- Pricing:
- Listing/creative:
- Review-risk mitigation:
- Sales talking point:

## Do Not Claim
- [Claims not supported by evidence or likely to trigger compliance/review risk]
```

## Recommendation Memo

```markdown
## Product Opportunity

Recommended target:
- Segment:
- User:
- Price:
- Core specs:
- Differentiators:

Why this is attractive:
- [Market signal]
- [Competitor gap]
- [Feasibility or positioning logic]

Risks:
- [Compliance, cost, supply, review, brand trust, price pressure]

Next evidence to collect:
- [Exact source or data point]
```

## Market Entry Strategy

Use this when the user needs a country/channel launch recommendation, not only a competitor matrix.

```markdown
## Market Entry Strategy - [Market]

Strategic thesis:
[One paragraph: why this market is enterable and what wedge to use.]

Channel allocation:
| Channel | Priority | Budget Share | Role | Key Actions |
|---|---|---:|---|---|
| [channel] | [P0/P1/P2] | [%] | [trust/content/brand/search/offline] | [actions] |

KOL/content matrix:
| Tier | Quantity | Type | Content Direction | Budget Share |
|---|---:|---|---|---:|
| Head | [count] | [type] | [creative angle] | [%] |
| Mid | [count] | [type] | [creative angle] | [%] |
| KOC | [count] | [type] | [creative angle] | [%] |

Compliance/service checklist:
| Item | Requirement | Recommendation | Timing |
|---|---|---|---|
| [certification/service] | [requirement] | [action] | [lead time] |

Launch milestones:
| Stage | Timing | Goal | Key Actions |
|---|---|---|---|
| Warm-up | [time] | [goal] | [actions] |
| Cold start | [time] | [goal] | [actions] |
| Growth | [time] | [goal] | [actions] |
| Stable | [time] | [goal] | [actions] |
```

## Full Market-Entry Report Structure

Use this when the user asks for a complete country/category report, not just a quick matrix.

```markdown
# [Country] [Category] Competitor Analysis And Market Entry Report

## 1. Executive Summary
- Market entry verdict:
- Winning wedge:
- Target price:
- Main risks:
- Next evidence needed:

## 2. Evidence / Source Map
[Use the Evidence / Source Map template.]

## 3. Market Overview
- Market/category size:
- Growth:
- User profile:
- Online/offline split:
- Price sensitivity:

## 4. Platform And Channel Landscape
- Platform shares:
- Platform roles:
- Promotion mechanics:
- Trust mechanisms:

## 5. Category And Brand Concentration
- Top brands:
- CR3/CR5 if available:
- White-label/no-brand share:
- Entry implication:

## 6. Top Competitor Matrix
[Normalize top SKUs and include own product if available.]

## 7. Price Band And Target Price Positioning
- Price bands:
- Direct anchor:
- Premium anchor:
- Cheaper value anchor:
- White-label floor:
- Price feasibility:

## 8. Review Pain Points And User Scenarios
- Top complaints:
- Top praise triggers:
- Local-language keywords:
- Scenario requirements:

## 9. Own-Product Fit
- Where we win:
- Where we lose:
- Table-stakes features:
- Differentiators:

## 10. Selling-Point Pillars
[2-4 pillars tied to evidence.]

## 11. Localized Claim System
[Claims by scenario, channel, and evidence/risk.]

## 12. Market Entry Strategy
- Strategic thesis:
- Channel allocation:
- KOL/KOC matrix:
- Compliance/service checklist:
- Launch milestones:

## 13. Data Gaps
[Fields that must be verified before launch or external use.]
```

## Data Gap Report

List missing or low-confidence fields before making high-stakes recommendations:

| Product | Missing Field | Why It Matters | Suggested Source |
|---|---|---|---|
| [product] | [field] | [impact] | [official page / marketplace listing / review scrape] |

## Four-Chapter Report Layout

Use this layout when the user asks for a report, presentation-like webpage, PDF-ready HTML, or a country-entry deliverable with a reference-report style.

```markdown
# [Country] [Category] Competitor Analysis Report

Cover
- Scope, report date, version, target product, target price, source families.

Contents

## Chapter 1. [Country] Market Overview
1.1 Ecommerce and consumer context
1.2 Platform/channel landscape
1.3 Category boundary and entry implication

## Chapter 2. [Category] Competitor Analysis
2.1 Category growth and concentration (only when sourced)
2.2 Brand/SKU landscape
2.3 Normalized competitor matrix
2.4 Price-band map
2.5 Review collection audit, word clouds, and pain points
2.6 User scenarios and local-language keywords

## Chapter 3. Product Selling Points And Differentiation
3.1 Own-product parameter overview
3.2 Line-by-line comparison with direct competitors
3.3 Three selling-point pillars
3.4 Strength/risk analysis
3.5 Price feasibility and position
3.6 Localized claim system

## Chapter 4. Market Entry Strategy
4.1 Winning wedge against the direct leader
4.2 Channel sequence and budget principles
4.3 KOL/KOC content matrix
4.4 Compliance, service, and listing trust checklist
4.5 Launch milestones

Closing Decision
- Enter / enter conditionally / hold.
- Required product, evidence, and operational conditions.
```

For output specifications and evidence guardrails, read `references/report-production-standard.md`.

## Quality Checklist

- All competitors use the same normalized field names.
- Prices are marked as RRP/list price vs street/deal price.
- Marketplace, country, and date are visible.
- Ranking and sales are not mixed across listing and ASIN levels.
- Specs with different units are normalized or clearly preserved.
- Review/customer claims are separated from official product claims.
- Review analysis states displayed denominator, unique usable n, pagination/source cap, stop reason, completeness label, and named sampling bias.
- Each recommendation ties back to at least one market signal and one product/spec implication.
- For local-market reports, platform/channel recommendations are tied to platform behavior, not just platform popularity.
- Local-language claims preserve the original phrase and include a plain translation.
- Compliance and service obligations are flagged before launch recommendations become final.
