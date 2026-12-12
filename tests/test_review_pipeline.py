"""Synthetic regression fixtures only; no market or consumer evidence."""
import sys
import unittest
import json
import subprocess
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_review_corpus import audit, build_parser, canonicalize, dedup_key, extract_record_list, parse_date, parse_rating, usable_text
from build_review_terms import build_terms
from normalize_review_export import normalize
from overseas_feedback_adapters import strip_text_quotes
from render_wordcloud_html import render_document


def row(index=1, **overrides):
    item = {"review_id": f"synthetic-{index}", "review_text_original": "发热严重但磁吸很牢", "review_rating": (index % 5) + 1,
            "review_date": "2026-10-01", "review_variant": "test-only", "review_language": "zh-CN", "listing_id": "synthetic-item",
            "product_key": "synthetic-model", "marketplace": "JD", "feedback_type": "ecommerce_review", "source_provider": "fixture",
            "source_url_or_endpoint": "https://example.test/item/1", "raw_response_path": "synthetic-fixture-only", "page": str(index // 10), "sort_mode": "mixed"}
    return {**item, **overrides}


def run_audit(rows, *options):
    args = build_parser().parse_args(["-", *options])
    return audit(rows, args, [])


class ReviewPipelineTests(unittest.TestCase):
    def test_all_payload_branches_and_replies(self):
        payload = {"data": [{"comments": [{"id": "c1", "content": "真实短评", "sub_comments": [{"id": "r1", "content": "回复短评"}]}]},
                            {"comments": [{"id": "c2", "content": "第二批次"}]}]}
        result = extract_record_list(payload)
        self.assertEqual([item["id"] for item in result], ["c1", "r1", "c2"])
        self.assertEqual(result[1]["parent_comment_id"], "c1")

    def test_empty_payload_is_not_a_review(self):
        self.assertEqual(extract_record_list({"data": {"comments": []}, "message": "success"}), [])

    def test_author_fields_never_become_review(self):
        item = canonicalize({"user": {"id": "person", "content": "profile"}, "comment_id": "comment", "content": "评价原文"})
        self.assertEqual(item["review_id"], "comment")
        self.assertEqual(item["review_text_original"], "评价原文")

    def test_chinese_short_review_and_boilerplate(self):
        self.assertTrue(usable_text({"review_text_original": "发热严重"}, 2))
        self.assertFalse(usable_text({"review_text_original": "此用户未填写评价内容"}, 2))

    def test_duplicate_richer_capture_preserved(self):
        result = run_audit([row(review_text_original=""), row(review_text_original="发热严重")])
        self.assertEqual(result["counts"]["unique_usable_reviews"], 1)
        self.assertEqual(result["counts"]["duplicate_rows"], 1)

    def test_more_than_total_never_census(self):
        result = run_audit([row(i) for i in range(25)], "--displayed-total", "20", "--denominator-comparable", "--stop-reason", "source_exhausted", "--terminal-evidence", "fixture")
        self.assertNotEqual(result["completeness_label"], "census_like")
        self.assertFalse(result["word_cloud_gate"]["allowed"])

    def test_census_requires_terminal_evidence(self):
        data = [row(i) for i in range(20)]
        options = ("--displayed-total", "20", "--denominator-comparable", "--stop-reason", "source_exhausted")
        self.assertNotEqual(run_audit(data, *options)["completeness_label"], "census_like")
        self.assertEqual(run_audit(data, *options, "--terminal-evidence", "fixture")["completeness_label"], "census_like")

    def test_missing_provenance_blocks_cloud(self):
        data = [row(i, source_url_or_endpoint=None) for i in range(30)]
        self.assertFalse(run_audit(data)["word_cloud_gate"]["allowed"])

    def test_social_rating_not_required(self):
        data = [row(i, feedback_type="social_comment", product_match_status="exact", content_id="test-post", review_rating=None) for i in range(20)]
        self.assertTrue(run_audit(data)["word_cloud_gate"]["allowed"])

    def test_mixed_population_not_pooled(self):
        data = [row(i) for i in range(20)] + [row(30, feedback_type="social_comment", content_id="post", product_match_status="exact")]
        self.assertFalse(run_audit(data)["word_cloud_gate"]["allowed"])

    def test_unknown_model_and_brand_excluded(self):
        data = [row(1, feedback_type="social_experience", experience_status="firsthand", product_match_status="probable"), row(2, author_role="brand")]
        self.assertEqual(run_audit(data)["counts"]["unique_usable_reviews"], 0)

    def test_ids_namespaced_by_post(self):
        first = canonicalize(row(feedback_type="social_comment", content_id="post1"))
        second = canonicalize(row(feedback_type="social_comment", content_id="post2"))
        self.assertNotEqual(dedup_key(first, 0), dedup_key(second, 1))

    def test_epoch_and_provider_variant(self):
        self.assertEqual(parse_date("1704067200000"), "2024-01-01")
        self.assertEqual(parse_date(1704067200.25), "2024-01-01")
        self.assertEqual(parse_date("1704067200000.25"), "2024-01-01")
        self.assertEqual(canonicalize({"rateContent": "发热严重", "purchasedSku": "blue"})["review_variant"], "blue")
        self.assertIsNone(parse_rating("0"))

    def test_normalizer_drops_profile_and_only_fills_missing(self):
        result = normalize([row(username="private", source_provider="actual")], {"source_provider": "fallback"})[0]
        self.assertNotIn("username", result)
        self.assertEqual(result["source_provider"], "actual")

    def test_terms_count_per_review_and_keep_negation(self):
        data = [row(i, review_text_original="不发热，磁吸很牢，磁吸很牢") for i in range(20)]
        codes = []
        for index, item in enumerate(data):
            _, key = dedup_key(canonicalize(item), index)
            codes.append({"record_key": key, "terms": [{"term": "不发热", "polarity": "positive"}, {"term": "磁吸很牢", "polarity": "positive"}, {"term": "磁吸很牢", "polarity": "positive"}]})
        result = build_terms(data, codes)["groups"][0]
        self.assertEqual(result["coded_n"], 20)
        self.assertEqual(len(result["terms"]), 2)
        self.assertTrue(all(term["unique_reviews"] == 20 for term in result["terms"]))
        self.assertTrue(result["word_cloud_gate"]["allowed"])

    def test_invented_phrase_is_rejected(self):
        item = row()
        _, key = dedup_key(canonicalize(item), 0)
        with self.assertRaises(ValueError):
            build_terms([item], [{"record_key": key, "terms": [{"term": "从未出现的卖点", "polarity": "positive"}]}])

    def test_cli_normalize_audit_and_terms(self):
        scripts = Path(__file__).resolve().parents[1] / "scripts"
        with tempfile.TemporaryDirectory() as temp_dir:
            folder = Path(temp_dir)
            raw = folder / "synthetic-raw.json"
            normalized = folder / "normalized.jsonl"
            audit_path = folder / "audit.json"
            codes_path = folder / "codes.json"
            terms_path = folder / "terms.json"
            raw.write_text(json.dumps({"data": [{"records": [row(i) for i in range(20)]}]}, ensure_ascii=False), encoding="utf-8")
            def invoke(script, *args):
                subprocess.run([sys.executable, "-B", str(scripts / script), *map(str, args)], check=True, capture_output=True, encoding="utf-8")
            invoke("normalize_review_export.py", raw, "--out", normalized)
            records = [json.loads(line) for line in normalized.read_text(encoding="utf-8").splitlines()]
            codes_path.write_text(json.dumps([{"record_key": item["record_key"], "terms": [{"term": "发热严重", "polarity": "negative"}]} for item in records]), encoding="utf-8")
            invoke("audit_review_corpus.py", normalized, "--out", audit_path)
            invoke("build_review_terms.py", normalized, "--codes", codes_path, "--out", terms_path)
            self.assertEqual(json.loads(audit_path.read_text(encoding="utf-8"))["counts"]["unique_usable_reviews"], 20)
            group = json.loads(terms_path.read_text(encoding="utf-8"))["groups"][0]
            self.assertTrue(group["word_cloud_gate"]["allowed"])
            self.assertEqual(group["terms"][0]["unique_reviews"], 20)

    def test_youtube_threads_use_comment_ids_and_keep_replies(self):
        payload = {"kind": "youtube#commentThreadListResponse", "items": [{"kind": "youtube#commentThread", "id": "thread-id",
            "snippet": {"videoId": "video-id", "totalReplyCount": 5, "topLevelComment": {"id": "parent-comment", "snippet": {"textOriginal": "Actual parent text", "authorChannelId": {"value": "private-channel"}, "likeCount": 4}}},
            "replies": {"comments": [{"id": "reply-comment", "snippet": {"textOriginal": "Actual reply text", "parentId": "parent-comment"}}]}}]}
        rows = extract_record_list(payload)
        self.assertEqual([item["review_id"] for item in rows], ["parent-comment", "reply-comment"])
        self.assertEqual(rows[1]["content_id"], "video-id")
        self.assertEqual(rows[1]["parent_comment_id"], "parent-comment")
        self.assertNotIn("authorChannelId", rows[0])
        self.assertEqual(len(rows), 2)  # Five reported replies never become five invented rows.

    def test_youtube_reply_export_accepts_verified_video_context(self):
        payload = {"content_id": "video", "items": [{"kind": "youtube#comment", "id": "reply", "snippet": {"parentId": "parent", "textDisplay": "Battery <b>failed</b>"}}]}
        item = extract_record_list(payload)[0]
        self.assertEqual(item["content_id"], "video")
        self.assertEqual(item["review_text_original"], "Battery failed")

    def test_reddit_votes_and_more_nodes_are_not_reviews(self):
        payload = {"kind": "Listing", "data": {"children": [
            {"kind": "t1", "data": {"id": "c1", "body": "Battery lasts well", "link_id": "t3_post", "score": 5, "permalink": "/r/test/comments/post/c1/", "created_utc": 1704067200,
             "replies": {"kind": "Listing", "data": {"children": [{"kind": "t1", "data": {"id": "c2", "body": "[deleted]"}}, {"kind": "more", "data": {"count": 100}}]}}}}]}}
        rows = extract_record_list(payload)
        self.assertEqual(len(rows), 1)
        self.assertIsNone(rows[0]["review_rating"])
        self.assertEqual(rows[0]["channel_family"], "forum")
        self.assertEqual(rows[0]["content_id"], "t3_post")

    def test_discourse_excludes_quoted_experience(self):
        payload = {"id": 50, "post_stream": {"stream": [1, 2, 3], "posts": [{"id": 2, "cooked": "<blockquote>Someone else says terrible</blockquote><p>Mine works well &amp; stays cool</p>", "reply_to_post_number": 1}]}}
        rows = extract_record_list(payload)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["review_text_original"], "Mine works well & stays cool")
        self.assertEqual(rows[0]["parent_id_kind"], "post_number")
        self.assertIsNone(rows[0]["marketplace"])

    def test_reddit_markdown_quotes_do_not_inflate_terms(self):
        payload = {"kind": "Listing", "data": {"children": [
            {"kind": "t1", "data": {"id": "one", "body": "> Battery overheats\n\nMine stays cool", "link_id": "t3_post"}},
            {"kind": "t1", "data": {"id": "two", "body": "> Only quoted text", "link_id": "t3_post"}}]}}
        rows = extract_record_list(payload)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["review_text_original"], "Mine stays cool")
        self.assertEqual(rows[0]["quote_handling"], "markdown_quote_blocks_removed")

    def test_discourse_quote_wrapper_drops_attribution(self):
        payload = {"id": 50, "post_stream": {"posts": [{"id": 2,
            "cooked": '<aside class="quote no-group"><div class="title">Private username said</div><blockquote>Copied complaint<blockquote>Nested quote</blockquote></blockquote></aside><p>My own experience</p>'}]}}
        rows = extract_record_list(payload)
        self.assertEqual(rows[0]["review_text_original"], "My own experience")

    def test_discourse_raw_nested_quotes_are_excluded(self):
        payload = {"id": 50, "post_stream": {"posts": [{"id": 2,
            "raw": '[quote="person"]Copied [quote]nested[/quote] text[/quote]\n> More copied\n\nMy own experience'}]}}
        rows = extract_record_list(payload)
        self.assertEqual(rows[0]["review_text_original"], "My own experience")
        self.assertEqual(rows[0]["quote_handling"], "raw_quote_blocks_removed")

    def test_mixed_countries_are_not_pooled(self):
        data = [row(i, country_or_region="JP") for i in range(20)] + [row(100, country_or_region="IN")]
        self.assertFalse(run_audit(data)["word_cloud_gate"]["allowed"])

    def test_store_country_is_not_review_origin(self):
        item = canonicalize(row(country_or_region="GB", country="US"))
        self.assertEqual(item["country_or_region"], "GB")
        self.assertIsNone(item["review_origin_country"])
        self.assertEqual(parse_rating("4,5 von 5 Sternen"), 4.5)

    def test_worldwide_same_id_keeps_market_scope(self):
        first = canonicalize(row(country_or_region="DE"))
        second = canonicalize(row(country_or_region="FR"))
        self.assertNotEqual(dedup_key(first, 0), dedup_key(second, 1))

    def test_known_original_id_deduplicates_provider_rewrites_in_same_scope(self):
        first = row(1, original_source="brand.example", original_review_id="original-1")
        second = row(2, original_source="brand.example", original_review_id="original-1")
        self.assertEqual(run_audit([first, second])["counts"]["duplicate_rows"], 1)

    def test_wordclouds_separate_store_and_origin_countries(self):
        data = [row(1, country_or_region="GB", review_origin_country="GB"), row(2, country_or_region="GB", review_origin_country="US")]
        codes = [{"record_key": dedup_key(canonicalize(item), i)[1], "terms": [{"term": "发热严重", "polarity": "negative"}]} for i, item in enumerate(data)]
        groups = build_terms(data, codes)["groups"]
        self.assertEqual(len(groups), 2)
        self.assertTrue(all(group["coded_n"] == 1 for group in groups))

    def test_multilingual_ratings_denominator_first(self):
        self.assertEqual(parse_rating("5つ星のうち4.5"), 4.5)
        self.assertEqual(parse_rating("5つ星のうち1.0"), 1.0)
        self.assertEqual(parse_rating("5개 중 2.5"), 2.5)
        self.assertEqual(parse_rating("4,0 sur 5 étoiles"), 4.0)
        self.assertEqual(parse_rating("3.5 out of 5 stars"), 3.5)

    def test_natural_language_dates_and_explicit_origin(self):
        self.assertEqual(parse_date("Reviewed in the United States on October 12, 2026"), "2026-10-12")
        self.assertEqual(parse_date("Reviewed in the United Kingdom on 5 November 2026"), "2026-11-05")
        self.assertEqual(parse_date("Rezension aus Deutschland vom 12. Oktober 2026"), "2026-10-12")
        self.assertEqual(parse_date("Commenté en France le 3 février 2026"), "2026-02-03")
        self.assertEqual(parse_date("2026年10月12日に日本でレビュー済み"), "2026-10-12")
        item = canonicalize(row(country_or_region="DE", review_date="Reviewed in the United States on October 12, 2026"))
        self.assertEqual(item["review_origin_country"], "US")
        self.assertEqual(item["country_basis"], "platform_explicit")

    def test_taobao_default_boilerplate_excluded(self):
        self.assertFalse(usable_text({"review_text_original": "此用户没有填写评价"}, 2))
        self.assertFalse(usable_text({"review_text_original": "该用户觉得商品很好，给出了5星好评"}, 2))

    def test_nested_source_dict_does_not_corrupt_context(self):
        payload = {"source": {"name": "wrapper"}, "reviews": [{"id": "r1", "content": "充电很快", "source_provider": "actual"}]}
        rows = extract_record_list(payload)
        self.assertEqual(len(rows), 1)
        self.assertEqual(canonicalize(rows[0])["source_provider"], "actual")

    def test_unclosed_bbcode_quote_preserves_post_body(self):
        cleaned = strip_text_quotes("[quote=user]Unclosed quote text\nStill readable experience")
        self.assertIn("Still readable experience", cleaned)

    def test_normalize_resolves_aliases_and_deduplicates(self):
        dup_rows = [
            row(1, review_text_original=""),
            row(1, review_text_original="磁吸稳固，发热轻微", source_provider=None),
        ]
        result = normalize(dup_rows, {"provider": "fallback_provider"}, deduplicate=True)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["review_text_original"], "磁吸稳固，发热轻微")
        self.assertEqual(result[0]["source_provider"], "fixture")

    def test_build_terms_merges_duplicates_case_normalizes_and_balances_skus(self):
        sku_a = [row(i, product_key="SKU-A", listing_id="A", country_or_region="US", review_origin_country="US",
                     review_text_original="Fast\ncharging and Battery lasts long" if i % 2 == 0 else "fast charging is great")
                 for i in range(20)]
        # Duplicate capture for SKU-A item 0 where shorter version holds the URL and longer version lacks URL
        sku_a_dup = [row(0, product_key="SKU-A", listing_id="A", country_or_region="US", review_origin_country="US",
                         review_text_original="Fast\ncharging and Battery lasts long with extra detail",
                         source_url_or_endpoint=None)]
        sku_b = [row(i, product_key="SKU-B", listing_id="B", country_or_region="US", review_origin_country="US",
                     review_text_original="Fast charging gets warm") for i in range(20)]
        all_rows = sku_a + sku_a_dup + sku_b
        codes = []
        for idx, item in enumerate(sku_a + sku_b):
            _, key = dedup_key(canonicalize(item), idx)
            terms = [{"term": "Fast charging" if idx % 2 == 0 else "fast charging", "polarity": "positive", "aspect": "charging"}]
            if item["product_key"] == "SKU-B":
                terms.append({"term": "gets warm", "polarity": "negative", "aspect": "heat"})
            codes.append({"record_key": key, "terms": terms})
        result = build_terms(all_rows, codes)
        self.assertEqual(len(result["groups"]), 2)
        group_a = next(g for g in result["groups"] if g["product_key"] == "SKU-A")
        self.assertTrue(group_a["word_cloud_gate"]["allowed"])
        self.assertEqual(len(group_a["terms"]), 1)
        self.assertEqual(group_a["terms"][0]["unique_reviews"], 20)
        self.assertEqual(group_a["aspect_summary"][0]["aspect"], "charging")
        self.assertEqual(len(result["balanced_multi_sku"]), 1)
        bal = result["balanced_multi_sku"][0]
        self.assertEqual(bal["sku_count"], 2)
        self.assertEqual(bal["terms"][0]["balanced_share"], 1.0)
        html_doc = render_document(result, translations={"fast charging": "快充"}, period="2026-10", standalone=True)
        self.assertIn("正向购买触发词云", html_doc)
        self.assertIn("快充", html_doc)


if __name__ == "__main__":
    unittest.main()
