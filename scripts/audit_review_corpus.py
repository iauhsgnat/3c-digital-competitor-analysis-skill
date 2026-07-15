#!/usr/bin/env python3
"""Audit review exports before word-cloud or sentiment analysis."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any, Iterable


ALIASES = {
    "review_id": ["review_id", "reviewid", "id", "评价id", "评论id"],
    "review_permalink": ["review_permalink", "review_url", "permalink", "评论链接", "评价链接"],
    "review_title": ["review_title", "title", "headline", "评论标题", "评价标题"],
    "review_text_original": [
        "review_text_original",
        "review_text",
        "review_body",
        "body",
        "content",
        "text",
        "comment",
        "评论内容",
        "评价内容",
        "评论文本",
        "评价文本",
    ],
    "review_rating": ["review_rating", "rating", "stars", "star_rating", "score", "评分", "星级"],
    "review_date": [
        "review_date_iso",
        "review_date_raw",
        "review_date",
        "date",
        "created_at",
        "published_at",
        "评论日期",
        "评价日期",
    ],
    "review_variant": ["review_variant", "variant", "variation", "style", "color", "size", "款式", "规格", "颜色"],
    "review_language": ["review_language", "language", "lang", "评论语言", "评价语言"],
    "listing_id": ["listing_id", "asin", "item_id", "product_id", "sku", "商品id", "产品id"],
    "parent_listing_id": ["parent_listing_id", "parent_asin", "parent_id", "父asin", "父商品id"],
    "product_name": ["product_name", "product", "item_name", "name", "商品名称", "产品名称"],
    "marketplace": ["marketplace", "platform", "amazon_domain", "site", "平台", "站点"],
    "country_or_region": ["country_or_region", "country", "region", "locale", "国家", "地区"],
    "source_provider": ["review_source_provider", "source_provider", "provider", "source", "数据源", "来源"],
    "source_skill": ["review_source_skill", "source_skill", "skill", "来源skill"],
    "page_or_cursor": [
        "review_page_or_cursor",
        "page_or_cursor",
        "page",
        "cursor",
        "next_page_token",
        "position_overall",
        "页码",
        "游标",
    ],
    "sort_mode": ["review_sort_mode", "sort_mode", "sort", "sort_by", "排序方式"],
    "rating_filter": ["review_rating_filter", "rating_filter", "star_filter", "评分筛选"],
    "verified_filter": ["review_verified_filter", "verified_filter", "已验证筛选"],
    "verified_purchase_flag": [
        "verified_purchase_flag",
        "verified_purchase",
        "verified",
        "is_verified",
        "已验证购买",
    ],
    "vine_or_incentivized_flag": ["vine_or_incentivized_flag", "vine", "incentivized", "激励评价"],
    "global_review_flag": ["global_review_flag", "global_review", "is_global", "全球评价"],
    "helpful_votes": ["helpful_votes", "helpful", "helpful_count", "有用票数"],
    "media_count": ["review_media_count", "media_count", "image_count", "video_count", "媒体数量"],
}


def normalized_key(value: Any) -> str:
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "", str(value).strip().lower())


NORMALIZED_ALIASES = {
    field: {normalized_key(alias) for alias in aliases + [field]}
    for field, aliases in ALIASES.items()
}


def flatten_record(value: Any, prefix: str = "") -> dict[str, Any]:
    flat: dict[str, Any] = {}
    if isinstance(value, dict):
        for key, child in value.items():
            path = f"{prefix}.{key}" if prefix else str(key)
            if isinstance(child, dict):
                flat.update(flatten_record(child, path))
            elif isinstance(child, list):
                flat[path] = json.dumps(child, ensure_ascii=False, sort_keys=True)
            else:
                flat[path] = child
    else:
        flat[prefix or "value"] = value
    return flat


def is_present(value: Any) -> bool:
    if value is None:
        return False
    text = str(value).strip()
    return text.lower() not in {"", "none", "null", "nan", "n/a", "na", "-", "--"}


def canonical_value(flat: dict[str, Any], field: str) -> Any:
    aliases = NORMALIZED_ALIASES[field]
    candidates: list[tuple[int, Any]] = []
    for key, value in flat.items():
        if not is_present(value):
            continue
        leaf = key.rsplit(".", 1)[-1]
        norm_full = normalized_key(key)
        norm_leaf = normalized_key(leaf)
        if norm_leaf in aliases:
            candidates.append((0, value))
        elif norm_full in aliases:
            candidates.append((1, value))
    return min(candidates, default=(99, None), key=lambda item: item[0])[1]


def canonicalize(record: dict[str, Any]) -> dict[str, Any]:
    flat = flatten_record(record)
    return {field: canonical_value(flat, field) for field in ALIASES}


def extract_record_list(value: Any) -> list[dict[str, Any]]:
    if isinstance(value, list):
        return [row for row in value if isinstance(row, dict)]
    if isinstance(value, dict):
        for key in ("reviews", "results", "items", "records", "data", "output"):
            if key in value:
                rows = extract_record_list(value[key])
                if rows:
                    return rows
        for child in value.values():
            rows = extract_record_list(child)
            if rows:
                return rows
        return [value]
    return []


def parse_delimited(text: str, delimiter: str | None = None) -> list[dict[str, Any]]:
    if delimiter is None:
        try:
            delimiter = csv.Sniffer().sniff(text[:8192], delimiters=",\t;|").delimiter
        except csv.Error:
            delimiter = ","
    return [dict(row) for row in csv.DictReader(io.StringIO(text), delimiter=delimiter)]


def parse_text(text: str, fmt: str, source_name: str) -> list[dict[str, Any]]:
    suffix = Path(source_name).suffix.lower()
    selected = fmt
    if selected == "auto":
        selected = {
            ".csv": "csv",
            ".tsv": "tsv",
            ".json": "json",
            ".jsonl": "jsonl",
            ".ndjson": "jsonl",
        }.get(suffix, "auto")

    if selected == "csv":
        return parse_delimited(text, ",")
    if selected == "tsv":
        return parse_delimited(text, "\t")
    if selected == "json":
        return extract_record_list(json.loads(text))
    if selected == "jsonl":
        return [json.loads(line) for line in text.splitlines() if line.strip()]

    try:
        return extract_record_list(json.loads(text))
    except json.JSONDecodeError:
        pass
    try:
        rows = [json.loads(line) for line in text.splitlines() if line.strip()]
        if rows and all(isinstance(row, dict) for row in rows):
            return rows
    except json.JSONDecodeError:
        pass
    return parse_delimited(text)


def load_inputs(paths: Iterable[str], fmt: str) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    rows: list[dict[str, Any]] = []
    summaries: list[dict[str, Any]] = []
    stdin_used = False
    for path_string in paths:
        if path_string == "-":
            if stdin_used:
                raise ValueError("stdin may be used only once")
            text = sys.stdin.read()
            source_name = "stdin"
            stdin_used = True
        else:
            path = Path(path_string)
            text = path.read_text(encoding="utf-8-sig")
            source_name = str(path.resolve())
        parsed = parse_text(text, fmt, source_name)
        rows.extend(parsed)
        summaries.append({"source": source_name, "rows": len(parsed)})
    return rows, summaries


def normalize_text(value: Any) -> str:
    text = "" if value is None else str(value)
    return re.sub(r"\s+", " ", text).strip()


def compact_text(value: Any) -> str:
    return re.sub(r"\W+", "", normalize_text(value).lower(), flags=re.UNICODE)


def parse_rating(value: Any) -> float | None:
    if not is_present(value):
        return None
    match = re.search(r"(?<!\d)([0-5](?:\.\d+)?)(?!\d)", str(value))
    if not match:
        return None
    rating = float(match.group(1))
    return rating if 0 <= rating <= 5 else None


def parse_bool(value: Any) -> bool | None:
    if not is_present(value):
        return None
    norm = normalized_key(value)
    if norm in {"true", "yes", "y", "1", "verified", "是", "已验证", "已验证购买"}:
        return True
    if norm in {"false", "no", "n", "0", "unverified", "否", "未验证"}:
        return False
    return None


def parse_date(value: Any) -> str | None:
    if not is_present(value):
        return None
    text = normalize_text(value)
    match = re.search(r"(20\d{2})[\-/\.年](\d{1,2})[\-/\.月](\d{1,2})", text)
    if match:
        try:
            return datetime(int(match.group(1)), int(match.group(2)), int(match.group(3))).date().isoformat()
        except ValueError:
            return None
    try:
        return datetime.fromisoformat(text.replace("Z", "+00:00")).date().isoformat()
    except ValueError:
        return None


def dedup_key(row: dict[str, Any], index: int) -> tuple[str, str]:
    review_id = normalize_text(row.get("review_id"))
    marketplace = normalize_text(row.get("marketplace")).lower()
    listing = normalize_text(row.get("listing_id") or row.get("parent_listing_id")).lower()
    if review_id:
        return "review_id", f"{marketplace}|{listing}|{review_id}"

    title = compact_text(row.get("review_title"))
    body = compact_text(row.get("review_text_original"))
    if body or title:
        parts = [
            marketplace,
            listing,
            title,
            body,
            normalize_text(row.get("review_rating")),
            normalize_text(row.get("review_date")),
            compact_text(row.get("review_variant")),
        ]
        digest = hashlib.sha256("|".join(parts).encode("utf-8")).hexdigest()
        return "content_hash", digest
    return "row_fallback", f"row-{index}"


def counter(values: Iterable[Any], limit: int = 50) -> dict[str, int]:
    counts = Counter(normalize_text(value) or "<missing>" for value in values)
    return dict(counts.most_common(limit))


def rate(missing: int, total: int) -> float | None:
    return round(missing / total, 4) if total else None


def audit(rows: list[dict[str, Any]], args: argparse.Namespace, inputs: list[dict[str, Any]]) -> dict[str, Any]:
    canonical = [canonicalize(row) for row in rows]
    raw_count = len(canonical)
    min_length = args.min_text_length

    groups: dict[str, list[tuple[int, dict[str, Any], str]]] = defaultdict(list)
    key_methods = Counter()
    for index, row in enumerate(canonical):
        method, key = dedup_key(row, index)
        key_methods[method] += 1
        groups[key].append((index, row, method))

    unique_rows = [entries[0][1] for entries in groups.values()]
    usable_rows = [
        row for row in unique_rows
        if len(compact_text(row.get("review_text_original"))) >= min_length
    ]
    meaningful_text_rows = sum(
        len(compact_text(row.get("review_text_original"))) >= min_length for row in canonical
    )
    unique_count = len(unique_rows)
    usable_count = len(usable_rows)
    duplicate_count = raw_count - unique_count

    ratings = [parse_rating(row.get("review_rating")) for row in usable_rows]
    parsed_ratings = [value for value in ratings if value is not None]
    star_bands = []
    for value in parsed_ratings:
        if value <= 2:
            star_bands.append("1-2")
        elif value < 4:
            star_bands.append("3")
        else:
            star_bands.append("4-5")

    parsed_dates = [parse_date(row.get("review_date")) for row in usable_rows]
    valid_dates = sorted(value for value in parsed_dates if value)
    source_values = [row.get("source_provider") or row.get("source_skill") for row in usable_rows]
    sort_values = [normalize_text(row.get("sort_mode")).lower() for row in usable_rows if is_present(row.get("sort_mode"))]
    verified_values = [parse_bool(row.get("verified_purchase_flag")) for row in usable_rows]
    known_verified = [value for value in verified_values if value is not None]
    global_values = [parse_bool(row.get("global_review_flag")) for row in usable_rows]
    known_global = [value for value in global_values if value is not None]

    missing_fields = {}
    for field in (
        "review_id",
        "review_text_original",
        "review_rating",
        "review_date",
        "review_variant",
        "review_language",
        "listing_id",
        "marketplace",
        "source_provider",
        "page_or_cursor",
        "sort_mode",
    ):
        missing = sum(not is_present(row.get(field)) for row in usable_rows)
        missing_fields[field] = {"count": missing, "rate": rate(missing, usable_count)}

    duplicate_source_examples = []
    for key, entries in groups.items():
        if len(entries) < 2:
            continue
        providers = sorted({
            normalize_text(entry[1].get("source_provider") or entry[1].get("source_skill")) or "<missing>"
            for entry in entries
        })
        duplicate_source_examples.append({
            "dedup_key": key if key.startswith("row-") else key[:80],
            "occurrences": len(entries),
            "sources": providers,
        })
    duplicate_source_examples.sort(key=lambda item: item["occurrences"], reverse=True)

    comparable_coverage = None
    if args.displayed_total is not None and args.denominator_comparable and args.displayed_total > 0:
        comparable_coverage = round(usable_count / args.displayed_total, 4)

    observed_pages = {
        normalize_text(row.get("page_or_cursor"))
        for row in canonical if is_present(row.get("page_or_cursor"))
    }
    star_band_count = len(set(star_bands))
    named_bias: list[str] = []
    if star_band_count == 1 and parsed_ratings:
        named_bias.append("single_star_band")
    if any(is_present(row.get("rating_filter")) for row in usable_rows):
        named_bias.append("rating_filter")
    if sort_values:
        unique_sorts = set(sort_values)
        if len(unique_sorts) == 1 and any(token in next(iter(unique_sorts)) for token in ("help", "top", "useful", "有用")):
            named_bias.append("helpful_or_top_only")
        if len(unique_sorts) == 1 and any(token in next(iter(unique_sorts)) for token in ("recent", "new", "latest", "最新")):
            named_bias.append("recent_only")
    if known_verified and all(known_verified):
        named_bias.append("verified_only")
    if known_global and any(known_global):
        named_bias.append("global_review_mix")
    if args.stop_reason == "source_cap":
        named_bias.append("source_cap")
    if missing_fields["review_variant"]["rate"] is not None and missing_fields["review_variant"]["rate"] > 0.5:
        named_bias.append("variant_scope_unresolved")
    if not observed_pages and raw_count >= 20:
        named_bias.append("pagination_unverifiable")
    named_bias = sorted(set(named_bias))

    severe_bias = any(bias in named_bias for bias in (
        "single_star_band",
        "helpful_or_top_only",
        "recent_only",
        "pagination_unverifiable",
    ))
    source_cap_blocks_census = (
        args.source_cap is not None
        and args.displayed_total is not None
        and args.source_cap < args.displayed_total
    )
    if (
        usable_count >= 20
        and args.stop_reason == "source_exhausted"
        and comparable_coverage is not None
        and comparable_coverage >= 0.95
        and not source_cap_blocks_census
        and not severe_bias
    ):
        completeness = "census_like"
    elif usable_count >= 100 and (star_band_count >= 2 or args.stop_reason == "source_exhausted") and not severe_bias:
        completeness = "broad_stratified"
    elif usable_count >= 50 and not severe_bias:
        completeness = "directional"
    elif usable_count >= 20:
        completeness = "limited"
    else:
        completeness = "unusable"

    issues: list[dict[str, str]] = []

    def issue(code: str, severity: str, message: str) -> None:
        issues.append({"code": code, "severity": severity, "message": message})

    if usable_count < 20:
        issue("word_cloud_blocked", "error", "Fewer than 20 unique reviews contain meaningful text.")
    elif usable_count < 50:
        issue("exploratory_only", "warning", "The corpus supports only an exploratory word cloud.")
    if raw_count and duplicate_count / raw_count > 0.1:
        issue("high_duplicate_rate", "warning", "More than 10% of raw rows are exact duplicates.")
    if usable_count and missing_fields["review_id"]["rate"] > 0.5:
        issue("weak_review_ids", "warning", "More than half of usable rows lack stable review IDs; hash deduplication is less reliable.")
    if usable_count and missing_fields["review_rating"]["rate"] > 0.2:
        issue("rating_coverage_low", "warning", "More than 20% of usable reviews lack ratings.")
    if usable_count and missing_fields["review_date"]["rate"] > 0.2:
        issue("date_coverage_low", "warning", "More than 20% of usable reviews lack dates.")
    if args.displayed_total is not None and not args.denominator_comparable:
        issue("coverage_not_calculated", "info", "A displayed total was supplied without confirming denominator comparability.")
    if comparable_coverage is not None and comparable_coverage > 1.0:
        issue("coverage_over_100_percent", "error", "Usable reviews exceed the stated same-scope denominator; check listing/variant/unit scope.")
    if args.stop_reason == "unknown":
        issue("unknown_stop_reason", "warning", "Collection stop reason is unknown.")
    for bias in named_bias:
        issue(f"bias_{bias}", "warning", f"Sampling bias detected or declared: {bias}.")

    coverage = {
        "product_name": counter(row.get("product_name") for row in usable_rows),
        "listing_id": counter(row.get("listing_id") for row in usable_rows),
        "marketplace": counter(row.get("marketplace") for row in usable_rows),
        "country_or_region": counter(row.get("country_or_region") for row in usable_rows),
        "rating": counter(str(value) if value is not None else None for value in ratings),
        "star_band": counter(star_bands),
        "variant": counter(row.get("review_variant") for row in usable_rows),
        "language": counter(row.get("review_language") for row in usable_rows),
        "source": counter(source_values),
        "sort_mode": counter(row.get("sort_mode") for row in usable_rows),
        "verified_purchase": counter(parse_bool(row.get("verified_purchase_flag")) for row in usable_rows),
        "page_or_cursor": counter(row.get("page_or_cursor") for row in usable_rows),
    }

    return {
        "audit_version": "1.0.0",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "inputs": inputs,
        "parameters": {
            "min_text_length": min_length,
            "displayed_total": args.displayed_total,
            "denominator_comparable": args.denominator_comparable,
            "source_cap": args.source_cap,
            "attempted_pages": args.attempted_pages,
            "successful_pages": args.successful_pages,
            "stop_reason": args.stop_reason,
        },
        "counts": {
            "raw_rows": raw_count,
            "rows_with_meaningful_text": meaningful_text_rows,
            "unique_rows_all": unique_count,
            "unique_usable_reviews": usable_count,
            "duplicate_rows": duplicate_count,
            "duplicate_rate": rate(duplicate_count, raw_count),
            "observed_page_or_cursor_count": len(observed_pages),
        },
        "deduplication": {
            "key_methods": dict(key_methods),
            "duplicate_source_examples": duplicate_source_examples[:20],
        },
        "retrieval_coverage": comparable_coverage,
        "date_range": {
            "earliest": valid_dates[0] if valid_dates else None,
            "latest": valid_dates[-1] if valid_dates else None,
            "parsed_date_count": len(valid_dates),
        },
        "missing_fields": missing_fields,
        "coverage": coverage,
        "named_bias": named_bias,
        "completeness_label": completeness,
        "issues": issues,
        "word_cloud_gate": {
            "allowed": usable_count >= 20,
            "mode": (
                "robust_subject_to_coverage" if usable_count >= 100 and completeness in {"census_like", "broad_stratified"}
                else "directional" if usable_count >= 50 and completeness != "limited"
                else "exploratory" if usable_count >= 20
                else "limited_keyword_signal_only"
            ),
        },
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Audit CSV/TSV/JSON/JSONL review exports before review intelligence analysis."
    )
    parser.add_argument("inputs", nargs="+", help="Review export paths, or '-' for stdin.")
    parser.add_argument("--format", choices=("auto", "csv", "tsv", "json", "jsonl"), default="auto")
    parser.add_argument("--out", help="Write JSON audit to this path; stdout is used when omitted.")
    parser.add_argument("--min-text-length", type=int, default=8, help="Minimum compact text length for a usable review.")
    parser.add_argument("--displayed-total", type=int, help="Displayed text-review denominator, if known.")
    parser.add_argument(
        "--denominator-comparable",
        action="store_true",
        help="Confirm numerator and displayed total use the same listing/variant/market/period/unit scope.",
    )
    parser.add_argument("--source-cap", type=int, help="Maximum review rows exposed by the source/provider.")
    parser.add_argument("--attempted-pages", type=int)
    parser.add_argument("--successful-pages", type=int)
    parser.add_argument(
        "--stop-reason",
        choices=("source_exhausted", "target_reached", "source_cap", "budget_cap", "auth_wall", "blocked", "error", "unknown"),
        default="unknown",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    if args.min_text_length < 1:
        parser.error("--min-text-length must be at least 1")
    if args.displayed_total is not None and args.displayed_total < 1:
        parser.error("--displayed-total must be positive")
    if args.source_cap is not None and args.source_cap < 1:
        parser.error("--source-cap must be positive")
    if (
        args.attempted_pages is not None
        and args.successful_pages is not None
        and args.successful_pages > args.attempted_pages
    ):
        parser.error("--successful-pages cannot exceed --attempted-pages")

    try:
        rows, inputs = load_inputs(args.inputs, args.format)
    except (OSError, ValueError, json.JSONDecodeError, csv.Error) as exc:
        parser.error(str(exc))
    result = audit(rows, args, inputs)
    output = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.out:
        Path(args.out).write_text(output, encoding="utf-8")
    else:
        sys.stdout.write(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
