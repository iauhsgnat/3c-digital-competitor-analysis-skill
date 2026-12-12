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
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path
from typing import Any, Iterable

from overseas_feedback_adapters import adapt_known_record


ALIASES = {
    "review_id": ["review_id", "reviewid", "comment_id", "commentId", "cid", "rate_id", "id", "评价id", "评论id"],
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
        "comment_text",
        "commentText",
        "rateContent",
        "rate_content",
        "评论内容",
        "评价内容",
        "评论文本",
        "评价文本",
    ],
    "review_rating": ["review_rating", "rating", "stars", "star_rating", "评分", "星级"],
    "review_date": [
        "review_date_iso",
        "review_date_raw",
        "review_date",
        "date",
        "created_at",
        "published_at",
        "publishedAt",
        "created_time",
        "create_time",
        "createTime",
        "rateDate",
        "datePublished",
        "评论日期",
        "评价日期",
    ],
    "review_variant": ["review_variant", "variant", "variation", "purchasedSku", "auctionSku", "productColor", "sku_info", "款式", "规格", "颜色"],
    "review_language": ["review_language", "language", "lang", "评论语言", "评价语言"],
    "listing_id": ["listing_id", "asin", "item_id", "itemId", "num_iid", "goods_id", "product_id", "sku_id", "商品id", "产品id"],
    "parent_listing_id": ["parent_listing_id", "parent_asin", "parent_id", "父asin", "父商品id"],
    "product_name": ["product_name", "product", "item_name", "name", "商品名称", "产品名称"],
    "marketplace": ["marketplace", "platform", "amazon_domain", "site", "平台", "站点"],
    "country_or_region": ["country_or_region", "store_country", "marketplace_country", "站点国家"],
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
    "feedback_type": ["feedback_type", "evidence_type", "语料类型"],
    "content_id": ["content_id", "note_id", "feed_id", "aweme_id", "status_id", "mid"],
    "parent_comment_id": ["parent_comment_id", "reply_id", "root_comment_id"],
    "product_key": ["product_key", "exact_model"],
    "product_match_status": ["product_match_status"],
    "experience_status": ["experience_status"],
    "author_role": ["author_role"],
    "disclosure_status": ["disclosure_status"],
    "source_url_or_endpoint": ["source_url_or_endpoint", "review_source_url_or_endpoint", "source_url", "sourceUrl", "url"],
    "raw_response_path": ["raw_response_path", "review_raw_response_path", "snapshot_path", "_input_path"],
    "target_market": ["target_market"],
    "review_origin_country": ["review_origin_country"],
    "country_basis": ["country_basis"],
    "channel_family": ["channel_family"],
    "syndication_group_id": ["syndication_group_id"],
    "original_review_id": ["original_review_id"],
    "original_source": ["original_source"],
    "parent_id_kind": ["parent_id_kind"],
    "quote_handling": ["quote_handling"],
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
    # Prefer exact top-level fields; nested user.id/user.content must never win.
    direct = {normalized_key(key): value for key, value in flat.items() if "." not in key}
    for alias in [field] + ALIASES[field]:
        value = direct.get(normalized_key(alias))
        if is_present(value):
            return value
    return None


def canonicalize(record: dict[str, Any]) -> dict[str, Any]:
    flat = flatten_record(record)
    result = {field: canonical_value(flat, field) for field in ALIASES}
    rating = record.get("reviewRating")
    if not is_present(result["review_rating"]) and isinstance(rating, dict):
        result["review_rating"] = rating.get("ratingValue")
    if not is_present(result["review_origin_country"]):
        origin = extract_review_origin_country(result["review_date"])
        if origin:
            result["review_origin_country"] = origin
            if not is_present(result["country_basis"]) or str(result["country_basis"]).strip().lower() == "unknown":
                result["country_basis"] = "platform_explicit"
    return result


def extract_record_list(value: Any, inherited: dict[str, Any] | None = None) -> list[dict[str, Any]]:
    context = dict(inherited or {})
    if isinstance(value, list):
        return [row for child in value for row in extract_record_list(child, context)]
    if not isinstance(value, dict):
        return []
    for field in ("marketplace", "country_or_region", "listing_id", "product_key", "content_id", "feedback_type", "source_provider", "source_url_or_endpoint", "page_or_cursor", "sort_mode", "target_market", "review_origin_country", "country_basis", "raw_response_path", "product_match_status"):
        item = canonical_value(value, field)
        if is_present(item) and not isinstance(item, (dict, list)):
            context[field] = item
    adapted = adapt_known_record(value, context)
    if adapted is not None:
        return adapted
    text = canonical_value(value, "review_text_original")
    rows = [{**context, **value}] if is_present(text) and not isinstance(text, (dict, list)) else []
    # Traverse every known payload branch, including replies, but not user/author objects.
    for key in ("reviews", "comments", "rateList", "rate_list", "results", "items", "records", "data", "output", "item", "list", "replies", "sub_comments", "subComments"):
        child = value.get(key)
        child_context = dict(context)
        if rows and key in {"replies", "sub_comments", "subComments"}:
            child_context["parent_comment_id"] = canonical_value(value, "review_id")
        if isinstance(child, (dict, list)):
            rows.extend(extract_record_list(child, child_context))
    return rows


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
        return [row for line in text.splitlines() if line.strip() for row in extract_record_list(json.loads(line))]

    try:
        return extract_record_list(json.loads(text))
    except json.JSONDecodeError:
        pass
    try:
        rows = [json.loads(line) for line in text.splitlines() if line.strip()]
        if rows and all(isinstance(row, dict) for row in rows):
            return extract_record_list(rows)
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
        if path_string == "-":
            rows.extend(dict(row) for row in parsed)
        else:
            rows.extend({**row, "_input_path": source_name} for row in parsed)
        summaries.append({"source": source_name, "rows": len(parsed)})
    return rows, summaries


def normalize_text(value: Any) -> str:
    text = "" if value is None else str(value)
    return re.sub(r"\s+", " ", text).strip()


def compact_text(value: Any) -> str:
    return re.sub(r"\W+", "", normalize_text(value).lower(), flags=re.UNICODE)


MONTH_MAP = {
    "jan": 1, "january": 1, "januar": 1, "janvier": 1, "enero": 1, "gennaio": 1, "janeiro": 1, "januari": 1,
    "feb": 2, "february": 2, "februar": 2, "février": 2, "fevrier": 2, "févr": 2, "fevr": 2, "febrero": 2, "febbraio": 2, "fevereiro": 2, "februari": 2,
    "mar": 3, "march": 3, "märz": 3, "marz": 3, "mär": 3, "mars": 3, "marzo": 3, "março": 3, "marco": 3, "maart": 3,
    "apr": 4, "april": 4, "avril": 4, "avr": 4, "abril": 4, "aprile": 4,
    "may": 5, "mai": 5, "mayo": 5, "maggio": 5, "maio": 5, "mei": 5,
    "jun": 6, "june": 6, "juni": 6, "juin": 6, "junio": 6, "giugno": 6, "junho": 6,
    "jul": 7, "july": 7, "juli": 7, "juillet": 7, "juil": 7, "julio": 7, "luglio": 7, "julho": 7,
    "aug": 8, "august": 8, "août": 8, "aout": 8, "agosto": 8, "augustus": 8,
    "sep": 9, "sept": 9, "september": 9, "septembre": 9, "septiembre": 9, "settembre": 9, "setembro": 9,
    "oct": 10, "october": 10, "oktober": 10, "okt": 10, "octobre": 10, "octubre": 10, "ottobre": 10, "outubro": 10,
    "nov": 11, "november": 11, "novembre": 11, "noviembre": 11, "novembro": 11,
    "dec": 12, "december": 12, "dezember": 12, "dez": 12, "décembre": 12, "decembre": 12, "déc": 12, "diciembre": 12, "dicembre": 12, "dezembro": 12,
}

ORIGIN_COUNTRY_PATTERNS = [
    (re.compile(r"\b(?:united states|u\.s\.a?\.?)\b|美国|アメリカ(?:合衆国)?|vereinigten staaten", re.IGNORECASE), "US"),
    (re.compile(r"\b(?:united kingdom|u\.k\.|great britain)\b|英国|イギリス|vereinigtes königreich|royaume-uni", re.IGNORECASE), "GB"),
    (re.compile(r"\b(?:germany|deutschland|allemagne|alemania|germania)\b|德国|ドイツ", re.IGNORECASE), "DE"),
    (re.compile(r"\b(?:japan|japon|japón|giappone)\b|日本", re.IGNORECASE), "JP"),
    (re.compile(r"\b(?:france|frankreich|francia)\b|法国|フランス", re.IGNORECASE), "FR"),
    (re.compile(r"\b(?:italy|italien|italie|italia)\b|意大利|イタリア", re.IGNORECASE), "IT"),
    (re.compile(r"\b(?:spain|spanien|espagne|españa|spagna)\b|西班牙|スペイン", re.IGNORECASE), "ES"),
    (re.compile(r"\b(?:india|indien|inde)\b|印度|インド", re.IGNORECASE), "IN"),
    (re.compile(r"\b(?:australia|australien|australie)\b|澳大利亚|オーストラリア", re.IGNORECASE), "AU"),
    (re.compile(r"\b(?:canada|kanada)\b|加拿大|カナダ", re.IGNORECASE), "CA"),
    (re.compile(r"\b(?:singapore|singapur|singapour)\b|新加坡|シンガポール", re.IGNORECASE), "SG"),
    (re.compile(r"\b(?:netherlands|niederlande|pays-bas|nederland)\b|荷兰|オランダ", re.IGNORECASE), "NL"),
    (re.compile(r"\b(?:poland|polen|pologne|polska)\b|波兰|ポーランド", re.IGNORECASE), "PL"),
    (re.compile(r"\b(?:sweden|schweden|suède|sverige)\b|瑞典|スウェーデン", re.IGNORECASE), "SE"),
    (re.compile(r"\b(?:belgium|belgien|belgique|belgië)\b|比利时|ベルギー", re.IGNORECASE), "BE"),
    (re.compile(r"\b(?:mexico|mexiko|mexique|méxico)\b|墨西哥|メキシコ", re.IGNORECASE), "MX"),
    (re.compile(r"\b(?:brazil|brasilien|brésil|brasil)\b|巴西|ブラジル", re.IGNORECASE), "BR"),
]


def extract_review_origin_country(text: Any) -> str | None:
    if not is_present(text):
        return None
    raw = normalize_text(text)
    if not re.search(r"reviewed in|rezension aus|commenté|revisado en|recensito in|レビュー済み|beoordeeld in|recension i|zrecenzowano w", raw, re.IGNORECASE):
        return None
    for pattern, code in ORIGIN_COUNTRY_PATTERNS:
        if pattern.search(raw):
            return code
    return None


def parse_rating(value: Any) -> float | None:
    if not is_present(value):
        return None
    text = str(value).replace(",", ".")
    # Denominator-first patterns (e.g., Amazon JP "5つ星のうち4.5", KR "5개 중 4.5", CN "5星中的4.5", TR "5 yıldız üzerinden 4.5")
    denom_first = re.search(
        r"(?<!\d)5(?:\.0)?\s*(?:つ星のうち|つ星中|星中(?:的)?|顆星中|颗星中|개\s*중|yıldız\s+üzerinden)\s*([0-5](?:\.\d+)?)(?!\d)",
        text,
        re.IGNORECASE,
    )
    if denom_first:
        rating = float(denom_first.group(1))
        return rating if 1 <= rating <= 5 else None
    # Numerator-before-denominator patterns (e.g., "4.5 out of 5", "4.5 von 5", "4.5/5", "4.5 sur 5")
    num_first = re.search(
        r"(?<!\d)([0-5](?:\.\d+)?)\s*(?:/|out\s+of|von|sur|de|su|di|van|av|z|颗星[，,]?\s*最多)\s*5(?:\.0)?(?!\d)",
        text,
        re.IGNORECASE,
    )
    if num_first:
        rating = float(num_first.group(1))
        return rating if 1 <= rating <= 5 else None
    match = re.search(r"(?<!\d)([0-5](?:\.\d+)?)(?!\d)", text)
    if not match:
        return None
    rating = float(match.group(1))
    return rating if 1 <= rating <= 5 else None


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
    if re.fullmatch(r"\d{10}(?:\.\d+)?|\d{13}(?:\.\d+)?", text):
        stamp = float(text) / (1000 if len(text.split(".")[0]) == 13 else 1)
        try:
            return datetime.fromtimestamp(stamp, timezone.utc).date().isoformat()
        except (ValueError, OverflowError, OSError):
            return None
    match = re.search(r"(20\d{2})[\-/\.年년]\s*(\d{1,2})[\-/\.月월]\s*(\d{1,2})", text)
    if match:
        try:
            return datetime(int(match.group(1)), int(match.group(2)), int(match.group(3))).date().isoformat()
        except ValueError:
            return None
    # Natural-language "Month DD, YYYY" (e.g., "October 12, 2026", "Oct 12 2026")
    month_day_year = re.search(r"\b([A-Za-zÀ-ÿ]+)\.?\s+(\d{1,2})(?:st|nd|rd|th)?,?\s+(20\d{2})\b", text)
    if month_day_year:
        month = MONTH_MAP.get(month_day_year.group(1).lower())
        if month:
            try:
                return datetime(int(month_day_year.group(3)), month, int(month_day_year.group(2))).date().isoformat()
            except ValueError:
                return None
    # Natural-language "DD Month YYYY" (e.g., "12 October 2026", "12. Oktober 2026", "12 de octubre de 2026")
    day_month_year = re.search(
        r"\b(\d{1,2})\.?\s+(?:de\s+|of\s+)?([A-Za-zÀ-ÿ]+)\.?\s+(?:de\s+)?(20\d{2})\b",
        text,
        re.IGNORECASE,
    )
    if day_month_year:
        month = MONTH_MAP.get(day_month_year.group(2).lower())
        if month:
            try:
                return datetime(int(day_month_year.group(3)), month, int(day_month_year.group(1))).date().isoformat()
            except ValueError:
                return None
    try:
        return datetime.fromisoformat(text.replace("Z", "+00:00")).date().isoformat()
    except ValueError:
        try:
            return parsedate_to_datetime(text).date().isoformat()
        except (ValueError, TypeError, OverflowError):
            return None


def dedup_key(row: dict[str, Any], index: int) -> tuple[str, str]:
    review_id = normalize_text(row.get("review_id"))
    marketplace = normalize_text(row.get("marketplace")).lower()
    listing = normalize_text(row.get("listing_id") or row.get("parent_listing_id")).lower()
    population = normalize_text(row.get("feedback_type")) or "unknown"
    scope = normalize_text(row.get("content_id")) if population.startswith("social") else normalize_text(row.get("parent_listing_id") or row.get("listing_id"))
    country = normalize_text(row.get("country_or_region"))
    namespace = f"{marketplace}|{country}|{population}|{scope}"
    if is_present(row.get("original_source")) and is_present(row.get("original_review_id")):
        return "original_review_id", f'{namespace}|{row["original_source"]}|{row["original_review_id"]}'
    if review_id:
        return "review_id", f"{namespace}|{review_id}"

    title = compact_text(row.get("review_title"))
    body = compact_text(row.get("review_text_original"))
    if body or title:
        parts = [
            namespace,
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


def usable_text(row: dict[str, Any], min_length: int) -> bool:
    text = compact_text(row.get("review_text_original"))
    boilerplate = {
        "此用户未填写评价内容",
        "此用户未填写评价",
        "此用户没有填写评价",
        "此用户没有填写评价内容",
        "此用户没有填写评论",
        "此用户未填写评论",
        "用户未填写评价",
        "用户未及时作出评价系统默认好评",
        "该用户觉得商品很好给出了5星好评",
        "系统默认好评",
        "默认好评",
        "好评",
        "很好",
        "不错",
        "满意",
    }
    return len(text) >= min_length and text not in boilerplate


def merge_duplicates(
    canonical_rows: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, list[tuple[int, dict[str, Any], str]]], Counter]:
    groups: dict[str, list[tuple[int, dict[str, Any], str]]] = defaultdict(list)
    key_methods: Counter = Counter()
    for index, row in enumerate(canonical_rows):
        method, key = dedup_key(row, index)
        key_methods[method] += 1
        groups[key].append((index, row, method))

    unique_rows: list[dict[str, Any]] = []
    for key, entries in groups.items():
        # Keep the richest version, then fill missing metadata from duplicate captures.
        ranked = sorted(
            (entry[1] for entry in entries),
            key=lambda row: (
                len(normalize_text(row.get("review_text_original"))),
                sum(is_present(v) for v in row.values()),
            ),
            reverse=True,
        )
        merged = dict(ranked[0])
        for row in ranked[1:]:
            for field, value in row.items():
                if not is_present(merged.get(field)) and is_present(value):
                    merged[field] = value
        merged["_dedup_key"] = key
        unique_rows.append(merged)
    return unique_rows, groups, key_methods


def is_eligible_row(row: dict[str, Any], min_length: int = 2) -> bool:
    kind = normalize_text(row.get("feedback_type"))
    if row.get("author_role") in {"brand", "seller"}:
        return False
    if kind.startswith("social") and row.get("product_match_status") != "exact":
        return False
    if kind == "social_experience" and row.get("experience_status") != "firsthand":
        return False
    if is_present(row.get("product_match_status")) and row.get("product_match_status") != "exact":
        return False
    return usable_text(row, min_length)


def counter(values: Iterable[Any], limit: int = 50) -> dict[str, int]:
    counts = Counter(normalize_text(value) or "<missing>" for value in values)
    return dict(counts.most_common(limit))


def rate(missing: int, total: int) -> float | None:
    return round(missing / total, 4) if total else None


def audit(rows: list[dict[str, Any]], args: argparse.Namespace, inputs: list[dict[str, Any]]) -> dict[str, Any]:
    canonical = [canonicalize(row) for row in rows]
    raw_count = len(canonical)
    min_length = args.min_text_length

    unique_rows, groups, key_methods = merge_duplicates(canonical)
    usable_rows = [row for row in unique_rows if is_eligible_row(row, min_length)]
    meaningful_text_rows = sum(
        usable_text(row, min_length) for row in canonical
    )
    unique_count = len(unique_rows)
    usable_count = len(usable_rows)
    duplicate_count = raw_count - unique_count
    populations = {normalize_text(row.get("feedback_type")) or "unknown" for row in usable_rows}
    products = {normalize_text(row.get("product_key") or row.get("listing_id")) or "<missing>" for row in usable_rows}
    marketplaces = {normalize_text(row.get("marketplace")) or "<missing>" for row in usable_rows}
    countries = {normalize_text(row.get("country_or_region")) or "<unknown>" for row in usable_rows}
    origins = {normalize_text(row.get("review_origin_country")) or "<unknown>" for row in usable_rows}
    social_only = bool(populations) and populations <= {"social_comment", "social_experience"}
    single_scope = len(populations) == len(products) == len(marketplaces) == len(countries) == len(origins) == 1 and "unknown" not in populations and "<missing>" not in products and "<missing>" not in marketplaces
    def traceable(row: dict[str, Any]) -> bool:
        url = normalize_text(row.get("review_permalink") or row.get("source_url_or_endpoint"))
        content_scoped = not normalize_text(row.get("feedback_type")).startswith("social") or is_present(row.get("content_id"))
        return bool(content_scoped and re.match(r"^https?://", url) and is_present(row.get("raw_response_path")) and (is_present(row.get("source_provider")) or is_present(row.get("source_skill"))))
    traceable_count = sum(traceable(row) for row in usable_rows)
    population_known = bool(populations) and populations <= {"ecommerce_review", "social_comment", "social_experience"}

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
        "feedback_type",
        "product_key",
        "source_url_or_endpoint",
        "raw_response_path",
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
    if args.displayed_total is not None and args.denominator_comparable and args.displayed_total > 0 and single_scope:
        comparable_coverage = round(usable_count / args.displayed_total, 4)

    observed_pages = {
        f'{row.get("source_provider")}|{row.get("listing_id") or row.get("content_id")}|{row.get("sort_mode")}|{row.get("rating_filter")}|{normalize_text(row.get("page_or_cursor"))}'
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
    if not social_only and missing_fields["review_variant"]["rate"] is not None and missing_fields["review_variant"]["rate"] > 0.5:
        named_bias.append("variant_scope_unresolved")
    if not observed_pages and raw_count >= 20:
        named_bias.append("pagination_unverifiable")
    if not single_scope and usable_count:
        named_bias.append("mixed_or_unknown_scope")
    if traceable_count < usable_count:
        named_bias.append("incomplete_provenance")
    if "<unknown>" in countries or "<unknown>" in origins:
        named_bias.append("country_scope_unverified")
    named_bias = sorted(set(named_bias))

    severe_bias = any(bias in named_bias for bias in (
        "single_star_band",
        "helpful_or_top_only",
        "recent_only",
        "pagination_unverifiable",
        "mixed_or_unknown_scope",
        "incomplete_provenance",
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
        and 0.95 <= comparable_coverage <= 1.0
        and args.terminal_evidence
        and not source_cap_blocks_census
        and not severe_bias
    ):
        completeness = "census_like"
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
    if args.stop_reason == "source_exhausted" and not args.terminal_evidence:
        issue("terminal_evidence_missing", "warning", "Source exhaustion was declared without a terminal-state evidence reference.")
    if not single_scope and args.denominator_comparable:
        issue("mixed_denominator_scope", "error", "A single displayed denominator cannot cover mixed/unknown product, marketplace, or feedback populations.")
    if usable_count and not population_known:
        issue("feedback_type_unresolved", "error", "Classify each row as ecommerce_review, social_experience, or social_comment before word clouds.")
    if traceable_count < usable_count:
        issue("provenance_incomplete", "error", "Each usable row needs an evidence URL, provider/Skill, and raw capture path.")
    for bias in named_bias:
        issue(f"bias_{bias}", "warning", f"Sampling bias detected or declared: {bias}.")

    coverage = {
        "product_name": counter(row.get("product_name") for row in usable_rows),
        "listing_id": counter(row.get("listing_id") for row in usable_rows),
        "marketplace": counter(row.get("marketplace") for row in usable_rows),
        "country_or_region": counter(row.get("country_or_region") for row in usable_rows),
        "review_origin_country": counter(row.get("review_origin_country") for row in usable_rows),
        "country_basis": counter(row.get("country_basis") for row in usable_rows),
        "syndication_group_id": counter(row.get("syndication_group_id") for row in usable_rows),
        "rating": counter(str(value) if value is not None else None for value in ratings),
        "star_band": counter(star_bands),
        "variant": counter(row.get("review_variant") for row in usable_rows),
        "language": counter(row.get("review_language") for row in usable_rows),
        "source": counter(source_values),
        "sort_mode": counter(row.get("sort_mode") for row in usable_rows),
        "verified_purchase": counter(parse_bool(row.get("verified_purchase_flag")) for row in usable_rows),
        "page_or_cursor": counter(row.get("page_or_cursor") for row in usable_rows),
        "feedback_type": counter(row.get("feedback_type") for row in usable_rows),
        "content_id": counter(row.get("content_id") for row in usable_rows),
        "product_key": counter(row.get("product_key") for row in usable_rows),
    }

    return {
        "audit_version": "2.1.0",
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
            "terminal_evidence": args.terminal_evidence,
        },
        "counts": {
            "raw_rows": raw_count,
            "rows_with_meaningful_text": meaningful_text_rows,
            "unique_rows_all": unique_count,
            "unique_usable_reviews": usable_count,
            "unique_excluded_rows": unique_count - usable_count,
            "traceable_usable_reviews": traceable_count,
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
        "completeness_note": "Automatic labels are conservative. broad_stratified requires human verification of time, variant, star and source strata; sample size alone never proves it.",
        "population_groups": [
            {
                "product_key": key[0],
                "marketplace": key[1],
                "feedback_type": key[2],
                "country_or_region": key[3],
                "review_origin_country": key[4],
                "usable_n": count,
            }
            for key, count in sorted(
                Counter(
                    (
                        normalize_text(row.get("product_key") or row.get("listing_id")) or "<missing>",
                        normalize_text(row.get("marketplace")) or "<missing>",
                        normalize_text(row.get("feedback_type")) or "unknown",
                        normalize_text(row.get("country_or_region")) or "<unknown>",
                        normalize_text(row.get("review_origin_country")) or "<unknown>",
                    )
                    for row in usable_rows
                ).items()
            )
        ],
        "issues": issues,
        "word_cloud_gate": {
            "allowed": usable_count >= 20 and traceable_count == usable_count and single_scope and population_known and not any(item["severity"] == "error" for item in issues),
            "mode": (
                "blocked_fix_scope_or_provenance" if not single_scope or not population_known or traceable_count < usable_count or any(item["severity"] == "error" and item["code"] != "word_cloud_blocked" for item in issues)
                else "robust_subject_to_coverage" if usable_count >= 100 and completeness in {"census_like", "broad_stratified"}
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
    parser.add_argument("--min-text-length", type=int, default=2, help="Minimum compact length; boilerplate is excluded separately. Short Chinese feedback is retained.")
    parser.add_argument("--terminal-evidence", help="Path/URL of a saved terminal pagination state; required for census_like.")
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
        choices=("source_exhausted", "target_reached", "source_cap", "budget_cap", "auth_wall", "waiting_for_user_login", "browser_unavailable", "rate_limited", "stalled", "blocked", "error", "unknown"),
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
    if any(value is not None and value < 0 for value in (args.attempted_pages, args.successful_pages)):
        parser.error("page counts cannot be negative")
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
