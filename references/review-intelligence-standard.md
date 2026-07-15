# Review Intelligence And Word-Cloud Standard

Use this reference for every complete 3C competitor report that has access to review text, review-topic exports, or a review spreadsheet. Review intelligence is a core decision layer, equal in status to price, specifications, and sales evidence.

Before using this standard, follow `review-collection-source-routing.md` and run `scripts/audit_review_corpus.py` on the review-level export. A high review count on a Listing does not prove that the retrieved corpus is broad or representative.

## Mandatory Weight In A Full Report

When a usable review corpus exists:

- Give review intelligence its own numbered section in the competitor-analysis chapter.
- Allocate at least 20% of Chapter 2 analytical content to review evidence. Do not reduce it to one paragraph, a few quote cards, or a footnote below the spec matrix.
- Include at least one review-backed finding in the executive summary.
- Use review evidence in product requirements, selling-point pillars, listing content, risk controls, and launch validation.
- Do not let a word cloud replace quantitative review analysis. The required output is `visual word cloud + aspect/sentiment table + verbatim evidence + product implication`.

If usable review text is unavailable, retain the full section as a visible data gap and collection plan. Do not silently omit it.

## Required Review Section

A complete report must contain these five blocks in order:

1. **Corpus And Sampling**
   - platforms, country, language, products, period, collection date;
   - displayed denominator, raw rows, review-level text rows, deduplicated usable reviews, coded reviews, and verified-purchase coverage;
   - source/provider, page/cursor coverage, source cap, stop reason, sampling method, per-SKU cap, star/sort/time/variant/language coverage, exclusions, translation method, completeness label, named bias, and confidence.
2. **Positive And Negative Word Clouds**
   - two clearly separated clouds by default: purchase triggers and pain points;
   - preserve meaningful local-language phrases and show Chinese translations.
3. **Aspect-Sentiment Matrix**
   - mention count, unique-review share, positive/neutral/negative split, rating impact, and products affected.
4. **Competitor Review Comparison**
   - top praise, top complaints, distinctive issue, severity, review velocity, and opportunity for the target product;
   - add per-competitor mini clouds when sample sizes are sufficient.
5. **Decision Translation**
   - convert review evidence into product requirements, claims/proof, listing content, FAQ/service actions, and validation tests.

## Corpus Thresholds

Use deduplicated reviews with meaningful text:

- `n < 20`: no statistical word cloud. Show a `limited keyword signal` with visible low-confidence warning.
- `n = 20-49`: exploratory cloud; do not compare percentages between products unless sampling is balanced.
- `n = 50-99`: usable directional cloud and aspect comparison.
- `n >= 100`: robust category/competitor cloud, subject to platform and period coverage.

For competitor comparisons, keep the same period and platform mix. If one SKU has far more reviews, either cap each SKU to the same documented sample size or normalize mentions per 100 coded reviews. Show raw and normalized values separately.

Sample size alone is not sufficient. A 500-row corpus containing the same 10 reviews from repeated pages, only one-star reviews, or only a platform's inline top reviews remains limited. Apply the stricter of the sample-size threshold and the completeness/bias label from `review-collection-source-routing.md`.

## Corpus Acceptance Gate

Before tokenization or sentiment coding:

1. Verify exact listing/SKU and parent-child/variant scope.
2. Separate displayed rating/review counters from retrieved review records.
3. Confirm review-level original text and stable IDs or a documented fallback hash.
4. Deduplicate across pages, providers, translations, and repeated exports.
5. Audit coverage by star band, sort mode, period, variant, language/country, source, and verified status.
6. Record page/cursor state, provider/source cap, raw response path, paid-call cost, and one explicit stop reason.
7. Name selection bias, especially helpful/top-only, recent-only, critical-only, verified-only, global-review, parent-listing, anonymous-session, and source-cap bias.
8. Reject snippets, platform AI summaries, generated paraphrases, and unsourced keyword lists as corpus rows.

Use `negative_review_rate` only when the sample preserves or validly reweights the source's natural rating distribution. A low-star oversample can support issue discovery and severity analysis, but not the population negative rate.

## Token And Aspect Rules

- Count a word or phrase at most once per review for frequency weighting. Repetition inside one review must not inflate the cloud.
- Preserve meaningful multiword phrases such as `baterai awet`, `suara pecah`, `bass kencang`, `mudah dibawa`, `cepat panas`, or their equivalents in the target language.
- Merge spelling variants and true synonyms through a visible dictionary; do not merge concepts with different product implications.
- Remove brand names, product names, marketplace boilerplate, shipping-only language, generic category terms, and documented stop words.
- Keep the original-language token as the analytical key. Add Chinese translation separately; do not replace the original corpus before counting.
- Separate product-quality comments from logistics, seller service, authenticity, and packaging. They may require different owners and actions.

Recommended 3C aspects:

- sound/performance or charging performance;
- battery/endurance/capacity;
- heat/safety/reliability;
- size/weight/portability;
- material/build/durability;
- connection/compatibility/magnet/fit;
- controls/app/usability;
- price/value;
- packaging/accessories;
- seller/service/warranty/authenticity.

## Word-Cloud Weighting

Default weight is unique-review mention frequency, not raw token count:

```text
mention_share(term) = unique coded reviews mentioning term / coded reviews
display_weight(term) = sqrt(mention_share(term) / max_mention_share)
```

Use separate scales for positive and negative clouds so pain points remain visible even when positive reviews are more numerous. Do not use sentiment intensity, star rating, or business severity as hidden multipliers. If an alternative weight is used, show the formula beside the cloud.

For a balanced multi-competitor aggregate cloud:

```text
balanced_share(term) = mean(per-SKU unique-review mention share)
```

This prevents the product with the largest review count from visually dominating the category cloud.

## Visual Presentation Requirements

For HTML, webpage, slide, or PDF-ready reports:

- Render a real word-cloud composition, not a comma-separated keyword list or same-size tags.
- Use font size to encode the documented frequency weight. Keep letter spacing at 0.
- Recommended range: 14-44px for desktop and 12-30px for mobile, with no text overlap or clipping.
- Use semantic polarity colors: restrained positive palette and clearly distinct caution/negative palette. Do not encode frequency with color alone.
- Limit each cloud to 20-35 terms after cleaning; show the remainder in the aspect table.
- Keep terms horizontal where possible; use at most two orientations and never sacrifice readability for decoration.
- Preserve local-language phrases. Provide Chinese translation by adjacent legend, tooltip, or a paired top-terms table.
- Add a visible caption with `n`, market, platform, period, language, completeness label, stop reason, named bias, weighting, stop-word version, and whether sampling was balanced.
- Provide an accessible text/table equivalent. The word cloud must not be the only place where evidence appears.
- On mobile, scale or reflow the cloud without overlapping neighboring content. Verify the longest phrase fits.

Preferred layout:

```text
Review corpus and confidence
┌──────────────────────────┬──────────────────────────┐
│ Positive purchase cloud  │ Negative pain-point cloud│
└──────────────────────────┴──────────────────────────┘
Aspect × sentiment × competitor matrix
Representative original-language evidence
Product / listing / service implications
```

## Required Tables Around The Cloud

### Collection And Completeness Audit

| Product/SKU | Source | Displayed Denominator | Raw Rows | Unique Usable | Duplicate Rate | Star/Sort/Time/Variant Coverage | Source Cap | Stop Reason | Completeness | Named Bias |
|---|---|---:|---:|---:|---:|---|---:|---|---|---|

### Aspect-Sentiment Matrix

| Aspect | Unique Mentions | Share Of Coded Reviews | Positive | Neutral | Negative | Rating Impact | Main Products |
|---|---:|---:|---:|---:|---:|---:|---|

### Top-Term Audit Table

| Original Term/Phrase | Chinese Meaning | Polarity | Unique Reviews | Mention Share | Products | Example Review ID |
|---|---|---|---:|---:|---|---|

### Decision Translation

| Review Evidence | User Need/Risk | Product Requirement | Proof/Test | Listing/Content Action | Owner |
|---|---|---|---|---|---|

## Quality Gate

Reject or revise the report if:

- review analysis is shorter or less prominent than a minor feature subsection despite adequate corpus;
- the report shows a word cloud without a preceding collection/completeness audit;
- Listing review/rating counts, snippets, platform AI summaries, or aggregate topics are treated as review-level text;
- pagination, source cap, sort/filter state, stop reason, or cross-provider deduplication is missing;
- a helpful/top-only, recent-only, critical-only, verified-only, anonymous-session, global-review, or parent-listing sample is presented as representative without a warning;
- the cloud has no corpus note, sample size, period, or weighting definition;
- raw token count allows one long review or one high-volume SKU to dominate;
- positive and negative terms are mixed without polarity encoding;
- translated tokens replace original-language evidence;
- term sizes are decorative or manually chosen;
- a cloud is shown for fewer than 20 usable reviews without a low-confidence warning;
- percentages lack denominators or unequal SKU samples are compared as if balanced;
- user complaints do not produce concrete product, content, service, or test implications;
- the word cloud is present but no accessible table carries the same evidence.
