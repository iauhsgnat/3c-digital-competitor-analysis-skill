#!/usr/bin/env python3
"""Count source-backed, explicitly coded original phrases for word-cloud display."""
from __future__ import annotations

import argparse
import json
import math
import re
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from audit_review_corpus import (
    audit,
    build_parser,
    canonicalize,
    is_eligible_row,
    load_inputs,
    merge_duplicates,
    normalize_text,
)


def _phrase_in_text(phrase: str, original_text: str) -> bool:
    norm_phrase = normalize_text(phrase)
    norm_text = normalize_text(original_text)
    if not norm_phrase:
        return False
    if norm_phrase in norm_text:
        return True
    # Case-insensitive match for Latin/alphabetic languages after whitespace normalization.
    if norm_phrase.casefold() in norm_text.casefold():
        return True
    return False


def _canonical_term_key(phrase: str) -> str:
    norm = normalize_text(phrase)
    # Normalize case for alphabetic phrases so "Battery" and "battery" do not split frequency.
    if re.search(r"[A-Za-zÀ-ÿ]", norm):
        return norm.casefold()
    return norm


def build_terms(rows, codes, audit_options: list[str] | None = None):
    canonical_rows = [canonicalize(raw) for raw in rows]
    unique_rows, _, _ = merge_duplicates(canonical_rows)
    records: dict[str, dict[str, Any]] = {}
    for row in unique_rows:
        key = row.pop("_dedup_key")
        records[key] = row

    grouped = defaultdict(dict)
    seen_codes = set()
    for code in codes:
        key = code.get("record_key")
        if key not in records:
            raise ValueError(f"Unknown record_key: {key}")
        if key in seen_codes:
            raise ValueError(f"Duplicate coding record: {key}")
        seen_codes.add(key)
        row = records[key]
        if not is_eligible_row(row, 2):
            continue
        kind = row.get("feedback_type") or "unknown"
        group = (
            row.get("marketplace"),
            row.get("product_key") or row.get("listing_id"),
            kind,
            row.get("country_or_region"),
            row.get("review_origin_country"),
        )
        grouped[group][key] = {"row": row, "terms": []}
        for term in code.get("terms", []):
            phrase = term.get("term")
            if not isinstance(phrase, str) or not _phrase_in_text(phrase, str(row.get("review_text_original") or "")):
                raise ValueError(f"Coded phrase absent from original review: {key}: {phrase!r}")
            polarity = term.get("polarity")
            if polarity not in {"positive", "negative", "neutral"}:
                raise ValueError("polarity must be positive, negative, or neutral")
            grouped[group][key]["terms"].append(
                (normalize_text(phrase), polarity, normalize_text(term.get("aspect")) or "uncoded")
            )

    parse_args_list = ["-", *(audit_options if audit_options is not None else ["--stop-reason", "target_reached"])]
    output = []
    for group, members in grouped.items():
        material = [item["row"] for item in members.values()]
        args = build_parser().parse_args(parse_args_list)
        review_audit = audit(material, args, [])

        term_members: dict[tuple[str, str, str], set[str]] = defaultdict(set)
        display_variants: dict[tuple[str, str, str], Counter] = defaultdict(Counter)
        aspect_reviews: dict[str, dict[str, set[str]]] = defaultdict(
            lambda: {"all": set(), "positive": set(), "neutral": set(), "negative": set()}
        )

        for key, item in members.items():
            seen_in_review: set[tuple[str, str, str]] = set()
            for phrase, polarity, aspect in item["terms"]:
                norm_key = (_canonical_term_key(phrase), polarity, aspect)
                if norm_key not in seen_in_review:
                    seen_in_review.add(norm_key)
                    term_members[norm_key].add(key)
                    display_variants[norm_key][phrase] += 1
                aspect_reviews[aspect]["all"].add(key)
                aspect_reviews[aspect][polarity].add(key)

        maxima: dict[str, int] = defaultdict(int)
        for (_, polarity, _), keys in term_members.items():
            maxima[polarity] = max(maxima[polarity], len(keys))

        terms = []
        for norm_key, keys in sorted(term_members.items(), key=lambda pair: (-len(pair[1]), pair[0])):
            _, polarity, aspect = norm_key
            display_phrase = display_variants[norm_key].most_common(1)[0][0]
            terms.append(
                {
                    "term": display_phrase,
                    "polarity": polarity,
                    "aspect": aspect,
                    "unique_reviews": len(keys),
                    "mention_share": len(keys) / len(members),
                    "display_weight": math.sqrt(len(keys) / maxima[polarity]),
                    "example_record_keys": sorted(keys)[:3],
                }
            )

        aspects = []
        for aspect, buckets in sorted(aspect_reviews.items(), key=lambda pair: (-len(pair[1]["all"]), pair[0])):
            aspects.append(
                {
                    "aspect": aspect,
                    "unique_mentions": len(buckets["all"]),
                    "mention_share": round(len(buckets["all"]) / len(members), 4),
                    "positive_reviews": len(buckets["positive"]),
                    "neutral_reviews": len(buckets["neutral"]),
                    "negative_reviews": len(buckets["negative"]),
                }
            )

        output.append(
            {
                "marketplace": group[0],
                "product_key": group[1],
                "feedback_type": group[2],
                "country_or_region": group[3],
                "review_origin_country": group[4],
                "coded_n": len(members),
                "word_cloud_gate": review_audit["word_cloud_gate"],
                "completeness": review_audit["completeness_label"],
                "named_bias": review_audit["named_bias"],
                "terms": terms,
                "aspect_summary": aspects,
            }
        )

    # Balanced multi-SKU aggregate (mean of per-SKU mention shares within the same market/population scope).
    scope_buckets: dict[tuple[Any, Any, Any, Any], list[dict[str, Any]]] = defaultdict(list)
    for grp in output:
        scope = (grp["marketplace"], grp["feedback_type"], grp["country_or_region"], grp["review_origin_country"])
        scope_buckets[scope].append(grp)

    balanced_multi_sku = []
    for scope, grp_list in scope_buckets.items():
        if len(grp_list) < 2:
            continue
        sku_count = len(grp_list)
        term_shares: dict[tuple[str, str, str], list[tuple[str, float]]] = defaultdict(list)
        display_names: dict[tuple[str, str, str], Counter] = defaultdict(Counter)
        for grp in grp_list:
            for item in grp["terms"]:
                tkey = (_canonical_term_key(item["term"]), item["polarity"], item["aspect"])
                term_shares[tkey].append((grp["product_key"], item["mention_share"]))
                display_names[tkey][item["term"]] += item["unique_reviews"]
        max_pol: dict[str, float] = defaultdict(float)
        averaged = []
        for tkey, pairs in term_shares.items():
            mean_share = sum(share for _, share in pairs) / sku_count
            max_pol[tkey[1]] = max(max_pol[tkey[1]], mean_share)
            averaged.append((tkey, mean_share, sorted(sku for sku, _ in pairs)))
        balanced_terms = []
        for tkey, mean_share, skus in sorted(averaged, key=lambda row: (-row[1], row[0])):
            _, polarity, aspect = tkey
            balanced_terms.append(
                {
                    "term": display_names[tkey].most_common(1)[0][0],
                    "polarity": polarity,
                    "aspect": aspect,
                    "balanced_share": round(mean_share, 4),
                    "display_weight": round(math.sqrt(mean_share / max_pol[polarity]), 4) if max_pol[polarity] else 0.0,
                    "products_mentioning": skus,
                }
            )
        balanced_multi_sku.append(
            {
                "marketplace": scope[0],
                "feedback_type": scope[1],
                "country_or_region": scope[2],
                "review_origin_country": scope[3],
                "sku_count": sku_count,
                "products": [grp["product_key"] for grp in grp_list],
                "min_sku_coded_n": min(grp["coded_n"] for grp in grp_list),
                "terms": balanced_terms,
            }
        )

    return {
        "version": "1.1",
        "coding_method": "explicit original-language phrase coding; no inferred text",
        "groups": output,
        "balanced_multi_sku": balanced_multi_sku,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+")
    parser.add_argument("--codes", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument(
        "--stop-reason",
        choices=(
            "source_exhausted",
            "target_reached",
            "source_cap",
            "budget_cap",
            "auth_wall",
            "waiting_for_user_login",
            "browser_unavailable",
            "rate_limited",
            "stalled",
            "blocked",
            "error",
            "unknown",
        ),
        default="target_reached",
    )
    parser.add_argument("--displayed-total", type=int)
    parser.add_argument("--denominator-comparable", action="store_true")
    parser.add_argument("--source-cap", type=int)
    parser.add_argument("--terminal-evidence")
    args = parser.parse_args()
    audit_options = ["--stop-reason", args.stop_reason]
    if args.displayed_total is not None:
        audit_options.extend(["--displayed-total", str(args.displayed_total)])
    if args.denominator_comparable:
        audit_options.append("--denominator-comparable")
    if args.source_cap is not None:
        audit_options.extend(["--source-cap", str(args.source_cap)])
    if args.terminal_evidence:
        audit_options.extend(["--terminal-evidence", args.terminal_evidence])
    try:
        rows, _ = load_inputs(args.inputs, "auto")
        codes = json.loads(Path(args.codes).read_text(encoding="utf-8-sig"))
        if not isinstance(codes, list) or not all(isinstance(code, dict) for code in codes):
            raise ValueError("codes must be a JSON array of coding records")
        result = build_terms(rows, codes, audit_options=audit_options)
        Path(args.out).write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps({"groups": len(result["groups"]), "balanced_multi_sku": len(result["balanced_multi_sku"]), "out": args.out}))


if __name__ == "__main__":
    main()
