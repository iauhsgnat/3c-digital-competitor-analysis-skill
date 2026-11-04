#!/usr/bin/env python3
"""Count source-backed, explicitly coded original phrases for word-cloud display."""
from __future__ import annotations

import argparse
import json
import math
from collections import defaultdict
from pathlib import Path

from audit_review_corpus import audit, build_parser, canonicalize, dedup_key, load_inputs, normalize_text, usable_text


def build_terms(rows, codes):
    records = {}
    for index, raw in enumerate(rows):
        row = canonicalize(raw)
        _, key = dedup_key(row, index)
        if key not in records or len(normalize_text(row.get("review_text_original"))) > len(normalize_text(records[key].get("review_text_original"))):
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
        if not usable_text(row, 2):
            continue
        kind = row.get("feedback_type") or "unknown"
        if row.get("author_role") in {"brand", "seller"}:
            continue
        if kind.startswith("social") and row.get("product_match_status") != "exact":
            continue
        if kind == "social_experience" and row.get("experience_status") != "firsthand":
            continue
        if row.get("product_match_status") and row.get("product_match_status") != "exact":
            continue
        group = (row.get("marketplace"), row.get("product_key") or row.get("listing_id"), kind,
                 row.get("country_or_region"), row.get("review_origin_country"))
        grouped[group][key] = {"row": row, "terms": []}
        for term in code.get("terms", []):
            phrase = term.get("term")
            if not isinstance(phrase, str) or not phrase.strip() or phrase not in str(row.get("review_text_original") or ""):
                raise ValueError(f"Coded phrase absent from original review: {key}: {phrase!r}")
            polarity = term.get("polarity")
            if polarity not in {"positive", "negative", "neutral"}:
                raise ValueError("polarity must be positive, negative, or neutral")
            grouped[group][key]["terms"].append((phrase, polarity, term.get("aspect") or "uncoded"))
    output = []
    for group, members in grouped.items():
        material = [item["row"] for item in members.values()]
        args = build_parser().parse_args(["-", "--stop-reason", "target_reached"])
        review_audit = audit(material, args, [])
        term_members = defaultdict(set)
        for key, item in members.items():
            for term in set(item["terms"]):
                term_members[term].add(key)
        maxima = defaultdict(int)
        for (_, polarity, _), keys in term_members.items():
            maxima[polarity] = max(maxima[polarity], len(keys))
        terms = []
        for (phrase, polarity, aspect), keys in sorted(term_members.items(), key=lambda pair: (-len(pair[1]), pair[0])):
            terms.append({"term": phrase, "polarity": polarity, "aspect": aspect, "unique_reviews": len(keys),
                          "mention_share": len(keys) / len(members), "display_weight": math.sqrt(len(keys) / maxima[polarity]),
                          "example_record_keys": sorted(keys)[:3]})
        output.append({"marketplace": group[0], "product_key": group[1], "feedback_type": group[2],
                       "country_or_region": group[3], "review_origin_country": group[4],
                       "coded_n": len(members), "word_cloud_gate": review_audit["word_cloud_gate"],
                       "completeness": review_audit["completeness_label"], "named_bias": review_audit["named_bias"], "terms": terms})
    return {"version": "1.0", "coding_method": "explicit original-language phrase coding; no inferred text", "groups": output}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+")
    parser.add_argument("--codes", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    try:
        rows, _ = load_inputs(args.inputs, "auto")
        codes = json.loads(Path(args.codes).read_text(encoding="utf-8-sig"))
        if not isinstance(codes, list) or not all(isinstance(code, dict) for code in codes):
            raise ValueError("codes must be a JSON array of coding records")
        result = build_terms(rows, codes)
        Path(args.out).write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps({"groups": len(result["groups"]), "out": args.out}))


if __name__ == "__main__":
    main()
