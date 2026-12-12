/* Read-only page extractor. Adapted in part from BrowserAct (MIT); see
 * third_party/browseract-LICENSE.txt and references/bundled-review-adapters.md.
 * Pass this function to an authorized browser's evaluate API. It never logs in,
 * fetches endpoints, scrolls, clicks, or reads cookies. */
(config) => {
  const clean = value => value == null ? null : String(value).replace(/\s+/g, " ").trim() || null;
  const unwrap = value => value?.value !== undefined ? value.value : value?._value !== undefined ? value._value : value;
  const safeUrl = value => {
    if (typeof value !== "string" || !value.trim()) return null;
    try {
      const url = new URL(value, location.href);
      if (!/^https?:$/.test(url.protocol)) return null;
      url.username = "";
      url.password = "";
      for (const key of [...url.searchParams.keys()]) {
        if (!/^(id|item_id|itemId|goods_id|product_id|asin|sku|sku_id|note_id|aweme_id|v|lc|story_fbid|fbid|comment_id|reply_comment_id|page|p|pageNumber|filterByStar|sortBy|reviewerType)$/.test(key)) url.searchParams.delete(key);
      }
      url.hash = "";
      return url.href;
    } catch { return null; }
  };
  if (!config?.marketplace || !config?.product_key || !config?.feedback_type) {
    return {status: "config_required", message: "Provide marketplace, verified product_key and feedback_type.", records: []};
  }
  const common = {
    marketplace: config.marketplace,
    country_or_region: config.country_or_region || null,
    target_market: config.target_market || null,
    review_origin_country: config.review_origin_country || null,
    country_basis: config.country_basis || "unknown",
    product_key: config.product_key,
    product_match_status: config.product_match_status || "unverified",
    feedback_type: config.feedback_type,
    listing_id: config.listing_id || null,
    content_id: config.content_id || null,
    source_url_or_endpoint: safeUrl(location.href),
    source_provider: "rendered_page",
    review_language: config.language || document.documentElement.lang || null,
    page_or_cursor: config.page_or_cursor ?? null,
    sort_mode: config.sort_mode || "unknown",
    raw_response_path: config.snapshot_path || null,
    collection_date: new Date().toISOString(),
  };
  const numericId = value => typeof value === "number" && !Number.isSafeInteger(value) ? null : clean(value);
  const records = [];
  let hasMore = null;
  let nextCursor = null;
  let mode = config.mode || "dom";
  let cardCount = 0;
  if (mode === "xhs_state") {
    const noteId = numericId(config.content_id);
    const map = unwrap(window.__INITIAL_STATE__?.note?.noteDetailMap);
    const detail = unwrap(map?.[noteId]);
    const comments = unwrap(detail?.comments);
    const list = unwrap(comments?.list);
    if (!Array.isArray(list)) return {status: "page_state_unavailable", records: [], message: "Use current DOM or another documented adapter; no private endpoint is inferred."};
    const visit = (items, parent = null) => {
      for (const item of items) {
        const entry = unwrap(item);
        const id = numericId(unwrap(entry?.id));
        records.push({...common,
          review_id: id,
          parent_comment_id: parent,
          review_text_original: clean(unwrap(entry?.content)),
          review_date: unwrap(entry?.createTime) ?? null,
          helpful_votes: unwrap(entry?.likeCount) ?? null,
          review_rating: null,
        });
        const replies = unwrap(entry?.subComments || entry?.sub_comments);
        if (Array.isArray(replies)) visit(replies, id);
      }
    };
    visit(list);
    cardCount = list.length;
    const stateMore = unwrap(comments?.hasMore);
    hasMore = typeof stateMore === "boolean" ? stateMore : null;
    // Cursor is a runtime continuation value, not a source citation or credential.
    nextCursor = clean(unwrap(comments?.cursor));
  } else if (mode === "amazon_dom") {
    const scope = config.scope_selector ? document.querySelector(config.scope_selector) : document;
    if (!scope) return {status: "selector_stale", records: []};
    const cards = [...scope.querySelectorAll('[data-hook="review"]')].filter(node => node.getClientRects().length > 0);
    cardCount = cards.length;
    const textAt = (node, selector) => clean(node.querySelector(selector)?.textContent);
    const originPatterns = [
      [/\b(?:united states|u\.s\.a?\.?)\b|美国|アメリカ|vereinigten staaten/i, "US"],
      [/\b(?:united kingdom|u\.k\.|great britain)\b|英国|イギリス|vereinigtes königreich|royaume-uni/i, "GB"],
      [/\b(?:germany|deutschland|allemagne|alemania|germania)\b|德国|ドイツ/i, "DE"],
      [/\b(?:japan|japon|japón|giappone)\b|日本/i, "JP"],
      [/\b(?:france|frankreich|francia)\b|法国|フランス/i, "FR"],
      [/\b(?:italy|italien|italie|italia)\b|意大利|イタリア/i, "IT"],
      [/\b(?:spain|spanien|espagne|españa|spagna)\b|西班牙|スペイン/i, "ES"],
      [/\b(?:india|indien|inde)\b|印度|インド/i, "IN"],
      [/\b(?:australia|australien|australie)\b|澳大利亚|オーストラリア/i, "AU"],
      [/\b(?:canada|kanada)\b|加拿大|カナダ/i, "CA"],
      [/\b(?:singapore|singapur|singapour)\b|新加坡|シンガポール/i, "SG"],
      [/\b(?:netherlands|niederlande|pays-bas|nederland)\b|荷兰|オランダ/i, "NL"],
    ];
    const extractOrigin = dateText => {
      if (!dateText || !/reviewed in|rezension aus|commenté|revisado en|recensito in|レビュー済み|beoordeeld in/i.test(dateText)) return null;
      for (const [pattern, code] of originPatterns) {
        if (pattern.test(dateText)) return code;
      }
      return null;
    };
    for (const card of cards) {
      const body = textAt(card, '[data-hook="review-body"]');
      if (!body) continue;
      const dateText = textAt(card, '[data-hook="review-date"]');
      const explicitOrigin = common.review_origin_country || extractOrigin(dateText);
      const title =
        textAt(card, '[data-hook="review-title"] span:not([class])') ||
        textAt(card, '[data-hook="review-title"] > span:last-of-type');
      records.push({...common,
        review_origin_country: explicitOrigin,
        country_basis: explicitOrigin ? (common.country_basis === "unknown" ? "platform_explicit" : common.country_basis) : common.country_basis,
        review_id: clean(card.id || card.getAttribute("data-review-id")),
        review_permalink: safeUrl(card.querySelector('[data-hook="review-title"]')?.getAttribute("href")),
        review_text_original: body,
        review_title: title,
        review_rating: textAt(card, '[data-hook="review-star-rating"] .a-icon-alt, [data-hook="cmps-review-star-rating"] .a-icon-alt'),
        review_date: dateText,
        review_variant: textAt(card, '[data-hook="format-strip"]'),
        verified_purchase_flag: card.querySelector('[data-hook="avp-badge"], [data-hook="avp-badge-linkless"]') ? true : null,
        vine_or_incentivized_flag: card.querySelector('[data-hook="vine-review-badge"]') ? true : null,
        extraction_scope: "visible_amazon_reviews",
      });
    }
  } else if (mode === "public_jsonld") {
    const visit = value => {
      if (Array.isArray(value)) return value.forEach(visit);
      if (!value || typeof value !== "object") return;
      const types = [].concat(value["@type"] || []);
      if (types.includes("Review") && clean(value.reviewBody)) {
        records.push({...common,
          review_id: numericId(value["@id"]),
          review_title: clean(value.name),
          review_text_original: clean(value.reviewBody),
          review_rating: value.reviewRating?.ratingValue ?? null,
          review_date: clean(value.datePublished),
          extraction_scope: "inline_jsonld_sample",
        });
      }
      for (const key of ["@graph", "review", "reviews", "itemListElement", "item"]) if (value[key]) visit(value[key]);
    };
    for (const element of document.querySelectorAll('script[type="application/ld+json"]')) {
      try { visit(JSON.parse(element.textContent)); } catch { /* Ignore malformed optional markup. */ }
    }
    cardCount = records.length;
  } else {
    const taobao = mode === "taobao_dom";
    const scope = config.scope_selector ? document.querySelector(config.scope_selector) : document;
    if (!scope) return {status: "selector_stale", records: [], message: "Observed review scope is missing."};
    const cardSelector = config.card_selector || (taobao ? '[class*="Comment--"]' : null);
    const bodySelector = config.body_selector || (taobao ? '[class*="content--"], [class*="reviewContent--"], [class*="reviewText--"]' : null);
    if (!cardSelector || !bodySelector) return {status: "selectors_required", records: [], message: "Inspect current DOM and pass card/body selectors."};
    const textAt = (node, selector) => selector ? clean(node.querySelector(selector)?.textContent) : null;
    const cards = [...scope.querySelectorAll(cardSelector)].filter(node => node.getClientRects().length > 0);
    cardCount = cards.length;
    for (const card of cards) {
      const body = textAt(card, bodySelector);
      if (!body) continue; // Never use the whole card: it can include names, replies and UI labels.
      const header = taobao ? textAt(card, '[class*="userInfo--"], [class*="header--"]') : null;
      records.push({...common,
        review_id: clean(config.id_attribute ? card.getAttribute(config.id_attribute) : card.getAttribute("data-review-id")),
        parent_comment_id: config.parent_id_attribute ? clean(card.getAttribute(config.parent_id_attribute)) : null,
        review_permalink: config.permalink_selector ? safeUrl(card.querySelector(config.permalink_selector)?.getAttribute("href")) : null,
        review_text_original: body,
        review_date: textAt(card, config.date_selector) || header?.match(/\d{4}-\d{2}-\d{2}/)?.[0] || null,
        review_variant: textAt(card, config.variant_selector) || header?.match(/已购[：:]\s*([^\n|·]+)/)?.[1]?.trim() || null,
        review_rating: textAt(card, config.rating_selector),
        verified_purchase_flag: null,
      });
    }
    if (config.next_selector) {
      const next = scope.querySelector(config.next_selector);
      // Missing may mean hidden controls, a scroll list, or stale selectors, not source exhaustion.
      hasMore = next ? !(next.disabled || next.getAttribute("aria-disabled") === "true") : null;
    }
  }
  return {
    status: records.length ? "sample_captured" : "empty_unverified",
    mode,
    records,
    visible_or_loaded_cards: cardCount,
    captured: records.length,
    has_more_observed: hasMore,
    next_cursor_runtime: nextCursor,
    terminal_state_proven: false,
    note: "No end-to-end platform success is implied. Validate product, text and pagination before scaling.",
  };
}
