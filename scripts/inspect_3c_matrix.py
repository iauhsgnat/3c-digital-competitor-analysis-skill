#!/usr/bin/env python3
"""Inspect 3C competitor matrix spreadsheets.

The script accepts .xlsx, .csv, or .tsv files where products are usually columns
and attributes are rows. It emits compact JSON for downstream analysis.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
from dataclasses import dataclass
from typing import Any


MISSING_TOKENS = {"", "/", "?", "？", "n/a", "na", "none", "null", "-"}

FIELD_ALIASES = {
    "name": "product_name",
    "产品": "product_name",
    "主图": "hero_image",
    "asin": "marketplace_id",
    "brand": "brand",
    "model name": "model_name",
    "sku数量": "sku_count",
    "eu rrp": "list_price",
    "rrp": "list_price",
    "eu 到手价": "street_price",
    "到手价": "street_price",
    "印尼零售价": "local_currency_price",
    "印尼零售价 (idr/usd)": "local_currency_price",
    "印尼零售价（idr/usd）": "local_currency_price",
    "eu listing月销（以de为例）": "listing_monthly_sales",
    "listing月销": "listing_monthly_sales",
    "eu asin月销（以de为例）": "asin_monthly_sales",
    "asin月销": "asin_monthly_sales",
    "eu 小类排名": "category_rank",
    "月销量": "monthly_sales_estimate",
    "月销量（估算）": "monthly_sales_estimate",
    "月销量 (估算)": "monthly_sales_estimate",
    "评分": "rating",
    "数据平台": "platform",
    "平台": "platform",
    "gmv份额": "platform_gmv_share",
    "用户访问率": "platform_visit_share",
    "月访问量": "platform_monthly_visits",
    "核心优势": "platform_role",
    "价格带": "price_band",
    "销量占比": "sales_share",
    "竞争程度": "competition_intensity",
    "代表品牌": "representative_brands",
    "市场份额": "market_share_estimate",
    "定位": "positioning",
    "主要销售平台": "platform",
    "差评率": "negative_review_rate",
    "主要差评原因": "negative_review_reasons",
    "使用场景": "user_scenario",
    "占比（估算）": "scenario_share",
    "核心需求": "core_need",
    "关键产品要求": "product_requirement",
    "典型印尼语描述": "local_language_phrase",
    "中文话术": "localized_claim_cn",
    "印尼语话术": "localized_claim_local",
    "适用渠道": "claim_channel",
    "kol层级": "kol_tier",
    "数量": "kol_quantity",
    "类型": "kol_type",
    "内容方向": "content_direction",
    "预算占比": "budget_share",
    "合规项": "compliance_item",
    "要求": "requirement",
    "建议": "recommendation",
    "阶段": "launch_phase",
    "时间": "launch_timing",
    "目标": "launch_goal",
    "关键动作": "key_actions",
    "max": "max_output_or_protocol",
    "battery capability": "capacity",
    "battery": "battery",
    "battery average life": "battery_life",
    "电池/续航": "battery_life",
    "续航": "battery_life",
    "size": "dimensions",
    "dimensions": "dimensions",
    "weight": "weight",
    "重量": "weight",
    "尺寸(mm)": "dimensions",
    "color": "color",
    "special feature": "hero_features",
    "number of outlets": "ports",
    "screen": "display_screen",
    "speaker maximum output power": "output_power",
    "输出功率": "output_power",
    "frequency response": "frequency_response",
    "connectivity technology": "connectivity",
    "audio output mode": "audio_output_mode",
    "input voltage": "input_voltage",
    "mounting type": "mounting_type",
    "material": "material",
    "speaker type": "speaker_type",
    "number of audio channels": "audio_channels",
    "bluetooth": "bluetooth_version",
    "蓝牙版本": "bluetooth_version",
    "蓝牙版 本": "bluetooth_version",
    "maximum range": "range",
    "bluetooth range": "bluetooth_range",
    "water resistance level": "water_resistance",
    "防水": "water_resistance",
    "防水等级": "water_resistance",
    "dsp": "dsp_chip",
    "dsp芯片": "dsp_chip",
    "includes": "included_accessories",
    "eu spare part availability duration": "spare_part_availability",
}

POWER_BANK_HINTS = {
    "mah",
    "power bank",
    "powerbank",
    "pd",
    "qi2",
    "magsafe",
    "outlets",
    "built in cable",
}

SPEAKER_HINTS = {
    "speaker",
    "bluetooth speaker",
    "watts",
    "w",
    "蓝牙音箱",
    "音箱",
    "输出功率",
    "续航",
    "dsp",
    "frequency response",
    "audio channels",
    "water resistance",
    "防水",
}

PLATFORM_HINTS = {
    "amazon": "Amazon",
    "asin": "Amazon",
    "shopee": "Shopee",
    "tokopedia": "Tokopedia",
    "tiktok shop": "TikTok Shop",
    "lazada": "Lazada",
    "京东": "JD",
    "天猫": "Tmall",
    "淘宝": "Taobao",
}


@dataclass
class Matrix:
    rows: list[list[Any]]
    source: str


def norm_text(value: Any) -> str:
    if value is None:
        return ""
    return str(value).strip()


def canonical_label(label: Any) -> str:
    raw = norm_text(label)
    squashed = re.sub(r"\s+", " ", raw).strip().lower()
    return FIELD_ALIASES.get(squashed, squashed.replace(" ", "_"))


def is_missing(value: Any) -> bool:
    text = norm_text(value).lower()
    return text in MISSING_TOKENS


def read_xlsx(path: str) -> Matrix:
    from openpyxl import load_workbook

    workbook = load_workbook(path, data_only=True)
    sheet = workbook.active
    rows: list[list[Any]] = []
    for row in sheet.iter_rows(values_only=True):
        values = [cell if cell is not None else "" for cell in row]
        if any(not is_missing(v) for v in values):
            rows.append(values)
    return Matrix(rows=rows, source=path)


def read_delimited(path: str, delimiter: str) -> Matrix:
    with open(path, newline="", encoding="utf-8-sig") as handle:
        rows = [row for row in csv.reader(handle, delimiter=delimiter)]
    rows = [row for row in rows if any(not is_missing(v) for v in row)]
    return Matrix(rows=rows, source=path)


def read_matrix(path: str) -> Matrix:
    ext = os.path.splitext(path)[1].lower()
    if ext == ".xlsx":
        return read_xlsx(path)
    if ext == ".csv":
        return read_delimited(path, ",")
    if ext == ".tsv":
        return read_delimited(path, "\t")
    raise SystemExit(f"Unsupported file type: {ext}")


def detect_product_row(rows: list[list[Any]]) -> int:
    for index, row in enumerate(rows[:8]):
        first = norm_text(row[0]).lower() if row else ""
        if first in {"name", "产品", "product", "product_name"}:
            return index
    return 0


def detect_category(rows: list[list[Any]]) -> str:
    text = " ".join(norm_text(cell).lower() for row in rows for cell in row)
    power_hits = sum(1 for hint in POWER_BANK_HINTS if hint in text)
    speaker_hits = sum(1 for hint in SPEAKER_HINTS if hint in text)
    if power_hits > speaker_hits and power_hits >= 2:
        return "power_bank"
    if speaker_hits > power_hits and speaker_hits >= 2:
        return "bluetooth_speaker"
    return "general_3c"


def detect_platforms(rows: list[list[Any]]) -> list[str]:
    text = " ".join(norm_text(cell).lower() for row in rows for cell in row)
    return sorted({name for hint, name in PLATFORM_HINTS.items() if hint in text})


def extract_products(matrix: Matrix) -> dict[str, Any]:
    rows = matrix.rows
    if not rows:
        return {"source": matrix.source, "products": [], "fields": []}

    product_row_index = detect_product_row(rows)
    product_row = rows[product_row_index]
    product_cols = [
        col for col in range(1, len(product_row)) if not is_missing(product_row[col])
    ]
    if not product_cols:
        widest = max(len(row) for row in rows)
        product_cols = list(range(1, widest))

    labels = []
    products = []
    for col in product_cols:
        name = norm_text(product_row[col]) or f"Product {col}"
        product = {"source_column": col + 1, "product_name": name, "fields": {}}
        products.append(product)

    for row_index, row in enumerate(rows):
        if not row:
            continue
        source_label = norm_text(row[0])
        if is_missing(source_label):
            continue
        canonical = canonical_label(source_label)
        product_values = [row[col] if col < len(row) else "" for col in product_cols]
        if canonical != "hero_image" and all(is_missing(value) for value in product_values):
            continue
        labels.append({"row": row_index + 1, "source_label": source_label, "field": canonical})
        for product, col in zip(products, product_cols):
            value = row[col] if col < len(row) else ""
            product["fields"][canonical] = {
                "source_label": source_label,
                "value": value,
                "missing": is_missing(value),
            }

    for product in products:
        missing = [
            field
            for field, payload in product["fields"].items()
            if payload.get("missing")
        ]
        product["missing_fields"] = missing

    return {
        "source": matrix.source,
        "category_guess": detect_category(rows),
        "platforms_detected": detect_platforms(rows),
        "row_count": len(rows),
        "product_count": len(products),
        "fields": labels,
        "products": products,
    }


def summarize(results: list[dict[str, Any]]) -> dict[str, Any]:
    all_fields: dict[str, int] = {}
    for result in results:
        for field in result["fields"]:
            all_fields[field["field"]] = all_fields.get(field["field"], 0) + 1
    return {
        "files": len(results),
        "categories": sorted({result["category_guess"] for result in results}),
        "total_products": sum(result["product_count"] for result in results),
        "field_frequency": dict(sorted(all_fields.items())),
        "results": results,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", help="Spreadsheet files to inspect")
    parser.add_argument("--out", help="Optional JSON output path")
    args = parser.parse_args()

    results = [extract_products(read_matrix(path)) for path in args.files]
    payload = summarize(results)
    text = json.dumps(payload, ensure_ascii=False, indent=2, default=str)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
