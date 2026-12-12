// Synthetic browser-state fixtures only; no live platform data or account access.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const source = fs.readFileSync(path.join(__dirname, '../scripts/browser_review_capture.js'), 'utf8');
const base = {marketplace: 'fixture', product_key: 'synthetic-model', feedback_type: 'ecommerce_review'};
function run(config, extra = {}) {
  const context = {URL, location: {href: 'https://example.test/item?id=1&xsec_token=secret&cookie=secret'},
                   document: {documentElement: {lang: 'zh'}, querySelectorAll: () => []}, window: {}, ...extra};
  return vm.runInNewContext(source, context)({...base, ...config});
}
test('missing identity configuration returns a concrete error', () => {
  assert.equal(run({product_key: null}).status, 'config_required');
});
test('JSON-LD aggregate count is never turned into review text', () => {
  const document = {documentElement: {}, querySelectorAll: () => [{textContent: JSON.stringify({'@type': 'Product', aggregateRating: {reviewCount: 1000}})}]};
  assert.equal(run({mode: 'public_jsonld'}, {document}).captured, 0);
});
test('actual public review is captured and sensitive URL parameters removed', () => {
  const document = {documentElement: {}, querySelectorAll: () => [{textContent: JSON.stringify({'@type': 'Product', review: [{'@type': 'Review', reviewBody: 'synthetic review', reviewRating: {ratingValue: 4}}]})}]};
  const result = run({mode: 'public_jsonld'}, {document});
  assert.equal(result.captured, 1);
  assert.equal(result.records[0].source_url_or_endpoint, 'https://example.test/item?id=1');
  assert.equal(result.records[0].extraction_scope, 'inline_jsonld_sample');
  assert.equal(result.terminal_state_proven, false);
});
test('XHS loaded comment and reply preserve hierarchy without user profiles', () => {
  const window = {__INITIAL_STATE__: {note: {noteDetailMap: {note1: {comments: {list: [{id: 'c1', content: 'synthetic parent', userInfo: {nickname: 'private'}, subComments: [{id: 'r1', content: 'synthetic reply'}]}], hasMore: true, cursor: 'runtime-cursor'}}}}}};
  const result = run({mode: 'xhs_state', content_id: 'note1', feedback_type: 'social_comment'}, {window});
  assert.equal(result.captured, 2);
  assert.equal(result.records[1].parent_comment_id, 'c1');
  assert.equal(result.has_more_observed, true);
  assert.equal('userInfo' in result.records[0], false);
});
test('DOM body never falls back to the whole card and absent next is unknown', () => {
  const cards = [{getClientRects: () => [1], querySelector: () => null, textContent: 'private user plus buttons'}];
  const document = {documentElement: {}, querySelectorAll: () => cards, querySelector: () => null};
  const result = run({mode: 'dom', card_selector: '.card', body_selector: '.missing', next_selector: '.next'}, {document});
  assert.equal(result.captured, 0);
  assert.equal(result.has_more_observed, null);
  assert.equal(result.status, 'empty_unverified');
});

test('YouTube video identity survives URL redaction', () => {
  const location = {href: 'https://www.youtube.com/watch?v=video123&lc=comment123&access_token=secret&tracking=secret'};
  const document = {documentElement: {}, querySelectorAll: () => [{textContent: JSON.stringify({'@type': 'Review', reviewBody: 'actual fixture text'})}]};
  const result = run({mode: 'public_jsonld'}, {document, location});
  assert.equal(result.records[0].source_url_or_endpoint, 'https://www.youtube.com/watch?v=video123&lc=comment123');
});

test('Amazon DOM preserves real IDs and missing permalink remains null', () => {
  const card = {id: 'review-real', getClientRects: () => [1], getAttribute: () => null,
    querySelector: selector => selector === '[data-hook="review-body"]' ? {textContent: 'Actual review text'} :
      selector.includes('review-star-rating') ? {textContent: '4,5 von 5 Sternen'} : null};
  const document = {documentElement: {}, querySelectorAll: () => [card]};
  const result = run({mode: 'amazon_dom', country_or_region: 'DE'}, {document});
  assert.equal(result.captured, 1);
  assert.equal(result.records[0].review_id, 'review-real');
  assert.equal(result.records[0].review_permalink, null);
  assert.equal(result.records[0].review_origin_country, null);
  assert.equal(result.records[0].verified_purchase_flag, null);
});

test('Amazon DOM extracts explicit review origin country and keeps pagination params in URL', () => {
  const card = {id: 'R12345', getClientRects: () => [1], getAttribute: () => null,
    querySelector: selector => {
      if (selector === '[data-hook="review-body"]') return {textContent: 'Stays cool while charging'};
      if (selector === '[data-hook="review-date"]') return {textContent: 'Rezension aus Deutschland vom 12. Oktober 2026'};
      if (selector.includes('avp-badge')) return {textContent: 'Verified Purchase'};
      return null;
    }};
  const location = {href: 'https://www.amazon.de/product-reviews/B0TEST?pageNumber=2&filterByStar=critical&sortBy=recent&cookie=secret'};
  const document = {documentElement: {lang: 'de-DE'}, querySelectorAll: () => [card]};
  const result = run({mode: 'amazon_dom', country_or_region: 'DE'}, {document, location});
  assert.equal(result.captured, 1);
  assert.equal(result.records[0].review_origin_country, 'DE');
  assert.equal(result.records[0].country_basis, 'platform_explicit');
  assert.equal(result.records[0].verified_purchase_flag, true);
  assert.equal(result.records[0].source_url_or_endpoint, 'https://www.amazon.de/product-reviews/B0TEST?pageNumber=2&filterByStar=critical&sortBy=recent');
});
