#!/usr/bin/env python3
"""Inspect 3C competitor matrix spreadsheets (.xlsx, .csv, .tsv).

Supports both column-oriented matrices (products as columns, attributes as rows)
and row-oriented exports (products as rows, attributes as columns), as well as
multi-sheet Excel workbooks. Emits compact JSON for downstream analysis.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
from dataclasses import dataclass
from typing import Any


MISSING_TOKENS = {"", "/", "?", "？", "n/a", "na", "none", "null", "-", "--"}

FIELD_ALIASES = {
    "name": "product_name",
    "product": "product_name",
    "product name": "product_name",
    "产品": "product_name",
    "产品名称": "product_name",
    "商品名称": "product_name",
    "型号": "model_name",
    "主图": "hero_image",
    "asin": "marketplace_id",
    "listing id": "marketplace_id",
    "item id": "marketplace_id",
    "sku": "sku_id",
    "brand": "brand",
    "品牌": "brand",
    "model name": "model_name",
    "model": "model_name",
    "sku数量": "sku_count",
    "eu rrp": "list_price",
    "rrp": "list_price",
    "msrp": "list_price",
    "list price": "list_price",
    "原价": "list_price",
    "eu 到手价": "street_price",
    "到手价": "street_price",
    "price": "street_price",
    "售价": "street_price",
    "价格": "street_price",
    "印尼零售价": "local_currency_price",
    "印尼零售价 (idr/usd)": "local_currency_price",
    "印尼零售价（idr/usd）": "local_currency_price",
    "eu listing月销（以de为例）": "listing_monthly_sales",
    "listing月销": "listing_monthly_sales",
    "eu asin月销（以de为例）": "asin_monthly_sales",
    "asin月销": "asin_monthly_sales",
    "eu 小类排名": "category_rank",
    "bsr": "category_rank",
    "小类排名": "category_rank",
    "月销量": "monthly_sales_estimate",
    "月销量（估算）": "monthly_sales_estimate",
    "月销量 (估算)": "monthly_sales_estimate",
    "monthly sales": "monthly_sales_estimate",
    "评分": "rating",
    "rating": "rating",
    "评论数": "review_count",
    "reviews": "review_count",
    "review count": "review_count",
    "数据平台": "platform",
    "平台": "platform",
    "platform": "platform",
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
    "主要销售平台": "primary_platform",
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
    "容量": "capacity",
    "电池容量": "capacity",
    "battery": "battery",
    "battery average life": "battery_life",
    "电池/续航": "battery_life",
    "续航": "battery_life",
    "size": "dimensions",
    "dimensions": "dimensions",
    "尺寸": "dimensions",
    "尺寸(mm)": "dimensions",
    "weight": "weight",
    "重量": "weight",
    "color": "color",
    "颜色": "color",
    "special feature": "hero_features",
    "卖点": "hero_features",
    "number of outlets": "ports",
    "接口": "ports",
    "screen": "display_screen",
    "speaker maximum output power": "output_power",
    "输出功率": "output_power",
    "功率": "output_power",
    "frequency response": "frequency_response",
    "connectivity technology": "connectivity",
    "audio output mode": "audio_output_mode",
    "input voltage": "input_voltage",
    "mounting type": "mounting_type",
    "material": "material",
    "材质": "material",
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
    "anc": "anc",
    "降噪": "anc",
    "codec": "audio_codec",
    "音频编码": "audio_codec",
    "includes": "included_accessories",
    "配件": "included_accessories",
    "eu spare part availability duration": "spare_part_availability",
}

ROW_HEADER_MARKERS = {
    "product_name",
    "marketplace_id",
    "brand",
    "model_name",
    "street_price",
    "list_price",
    "rating",
    "review_count",
    "monthly_sales_estimate",
    "asin_monthly_sales",
    "listing_monthly_sales",
    "category_rank",
    "capacity",
    "output_power",
    "weight",
    "dimensions",
    "platform",
}

CATEGORY_PATTERNS: dict[str, list[re.Pattern[str]]] = {
    "power_bank": [
        re.compile(r"(?:^|[\s\d])mah\b|毫安", re.I),
        re.compile(r"\bpower\s*bank\b|\bpowerbank\b|充电宝|移动电源", re.I),
        re.compile(r"\bqi2\b|\bmagsafe\b|磁吸", re.I),
        re.compile(r"\bbuilt[\s-]*in\s+cable\b|自带线", re.I),
        re.compile(r"\bpd\s*\d+w\b|(?:^|[\s\d])wh\b", re.I),
    ],
    "bluetooth_speaker": [
        re.compile(r"\bbluetooth\s+speaker\b|\bspeaker\b|蓝牙音箱|音箱", re.I),
        re.compile(r"\bdsp\b|frequency\s+response|audio\s+channels|低音|声道", re.I),
        re.compile(r"\bwater\s+resistance\b|\bipx[4-8]\b|\bip6[5-8]\b|防水等级", re.I),
        re.compile(r"\bwatts\b|输出功率", re.I),
    ],
    "earbuds_headphones": [
        re.compile(r"\bearbuds?\b|\bheadphones?\b|\btws\b|耳机|耳塞|头戴", re.I),
        re.compile(r"\banc\b|主动降噪|通透模式", re.I),
        re.compile(r"\bldac\b|\baptx\b|\baac\b|驱动单元|\bdriver\b", re.I),
        re.compile(r"充电盒|charging\s+case", re.I),
    ],
    "charger_adapter": [
        re.compile(r"\bgan\b|氮化镓|充电器|充电头|\badapter\b", re.I),
        re.compile(r"\bpps\b|\bpd\s*3\.[01]\b|\bqc\s*[34]\b", re.I),
        re.compile(r"插脚|foldable\s+plug|multi[\s-]*port|多口", re.I),
    ],
    "cable": [
        re.compile(r"\busb[\s-]*c\s+cable\b|\blightning\s+cable\b|数据线|充电线", re.I),
        re.compile(r"\be[\s-]*marker\b|(?:^|[\s\d])(?:100|240)w\b|编织|braided", re.I),
        re.compile(r"传输速率|(?:^|[\s\d])gbps\b|\busb\s*[34]\b", re.I),
    ],
    "hub_dock": [
        re.compile(r"\busb[\s-]*c\s+hub\b|\bdocking\s+station\b|扩展坞|拓展坞", re.I),
        re.compile(r"\bhdmi\b|\bdisplayport\b|\brj45\b|\bethernet\b|\bsd\s*card\b", re.I),
        re.compile(r"\bthunderbolt\b|雷电|\b4k@60\b", re.I),
    ],
}

PLATFORM_PATTERNS: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"\bamazon\b|\basin\b", re.I), "Amazon"),
    (re.compile(r"\bshopee\b", re.I), "Shopee"),
    (re.compile(r"\btokopedia\b", re.I), "Tokopedia"),
    (re.compile(r"\btiktok\s*shop\b", re.I), "TikTok Shop"),
    (re.compile(r"\blazada\b", re.I), "Lazada"),
    (re.compile(r"\brakuten\b|楽天", re.I), "Rakuten"),
    (re.compile(r"京东|\bjd\.com\b", re.I), "JD"),
    (re.compile(r"天猫|\btmall\b", re.I), "Tmall"),
    (re.compile(r"淘宝|\btaobao\b", re.I), "Taobao"),
    (re.compile(r"拼多多|\bpdd\b", re.I), "Pinduoduo"),
    (re.compile(r"抖音", re.I), "Douyin"),
]


@dataclass
class Matrix:
    rows: list[list[Any]]
    source: str
    sheet: str | None = None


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


def read_xlsx_sheets(path: str, sheet_name: str | None = None) -> list[Matrix]:
    try:
        from openpyxl import load_workbook
    except ModuleNotFoundError as exc:
        raise SystemExit(
            "Missing optional dependency 'openpyxl' required to read .xlsx files. "
            "Install with: pip install openpyxl (or export the sheet as .csv/.tsv)."
        ) from exc

    workbook = load_workbook(path, data_only=True)
    if sheet_name:
        if sheet_name not in workbook.sheetnames:
            raise SystemExit(
                f"Sheet {sheet_name!r} not found in {path}. Available: {', '.join(workbook.sheetnames)}"
            )
        selected = [sheet_name]
    else:
        selected = list(workbook.sheetnames)

    matrices: list[Matrix] = []
    for name in selected:
        sheet = workbook[name]
        rows: list[list[Any]] = []
        for row in sheet.iter_rows(values_only=True):
            values = [cell if cell is not None else "" for cell in row]
            if any(not is_missing(v) for v in values):
                rows.append(values)
        if rows:
            matrices.append(Matrix(rows=rows, source=path, sheet=name))
    return matrices or [Matrix(rows=[], source=path, sheet=selected[0] if selected else None)]


def read_delimited(path: str, delimiter: str) -> list[Matrix]:
    with open(path, newline="", encoding="utf-8-sig") as handle:
        rows = [row for row in csv.reader(handle, delimiter=delimiter)]
    rows = [row for row in rows if any(not is_missing(v) for v in row)]
    return [Matrix(rows=rows, source=path, sheet=None)]


def read_matrices(path: str, sheet_name: str | None = None) -> list[Matrix]:
    ext = os.path.splitext(path)[1].lower()
    if ext == ".xlsx":
        return read_xlsx_sheets(path, sheet_name=sheet_name)
    if ext == ".csv":
        return read_delimited(path, ",")
    if ext == ".tsv":
        return read_delimited(path, "\t")
    raise SystemExit(f"Unsupported file type: {ext}")


def read_matrix(path: str) -> Matrix:
    """Backward-compatible single-matrix reader (returns first non-empty sheet)."""
    return read_matrices(path)[0]


def detect_product_row(rows: list[list[Any]]) -> int:
    for index, row in enumerate(rows[:8]):
        first = norm_text(row[0]).lower() if row else ""
        if first in {"name", "产品", "product", "product_name", "产品名称", "商品名称"}:
            return index
    return 0


def detect_orientation(rows: list[list[Any]]) -> str:
    if len(rows) < 2:
        return "columns"
    first_row = rows[0]
    first_row_hits = sum(
        1
        for cell in first_row
        if not is_missing(cell) and canonical_label(cell) in ROW_HEADER_MARKERS
    )
    first_col_hits = sum(
        1
        for row in rows[:25]
        if row and not is_missing(row[0]) and canonical_label(row[0]) in ROW_HEADER_MARKERS
    )
    # If the top row looks strongly like a table header of product attributes (and col 0 is not mostly attribute labels), treat rows as products.
    if first_row_hits >= 3 and first_row_hits >= first_col_hits:
        return "rows"
    return "columns"


def detect_category(rows: list[list[Any]]) -> str:
    text = " ".join(norm_text(cell) for row in rows for cell in row)
    scores: dict[str, int] = {}
    for category, patterns in CATEGORY_PATTERNS.items():
        hits = sum(1 for pattern in patterns if pattern.search(text))
        if hits:
            scores[category] = hits
    if not scores:
        return "general_3c"
    ranked = sorted(scores.items(), key=lambda pair: (-pair[1], pair[0]))
    best_cat, best_hits = ranked[0]
    if best_hits < 2:
        return "general_3c"
    if len(ranked) > 1 and ranked[1][1] == best_hits:
        return "general_3c"
    return best_cat


def detect_platforms(rows: list[list[Any]]) -> list[str]:
    text = " ".join(norm_text(cell) for row in rows for cell in row)
    return sorted({name for pattern, name in PLATFORM_PATTERNS if pattern.search(text)})


def _assign_field(
    fields_map: dict[str, Any],
    duplicate_fields: list[dict[str, Any]],
    canonical: str,
    source_label: str,
    value: Any,
) -> None:
    payload = {
        "source_label": source_label,
        "value": value,
        "missing": is_missing(value),
    }
    if canonical not in fields_map:
        fields_map[canonical] = payload
    else:
        duplicate_fields.append({"field": canonical, **payload})


def _extract_products_columns(matrix: Matrix) -> dict[str, Any]:
    rows = matrix.rows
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
        products.append(
            {
                "source_column": col + 1,
                "product_name": name,
                "fields": {},
                "duplicate_fields": [],
            }
        )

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
            _assign_field(product["fields"], product["duplicate_fields"], canonical, source_label, value)

    for product in products:
        product["missing_fields"] = [
            field for field, payload in product["fields"].items() if payload.get("missing")
        ]
        if not product["duplicate_fields"]:
            product.pop("duplicate_fields")

    return {
        "source": matrix.source,
        "sheet": matrix.sheet,
        "orientation": "columns",
        "category_guess": detect_category(rows),
        "platforms_detected": detect_platforms(rows),
        "row_count": len(rows),
        "product_count": len(products),
        "fields": labels,
        "products": products,
    }


def _extract_products_rows(matrix: Matrix) -> dict[str, Any]:
    rows = matrix.rows
    header = rows[0]
    labels = []
    header_cols: list[tuple[int, str, str]] = []
    for col_index, cell in enumerate(header):
        source_label = norm_text(cell)
        if is_missing(source_label):
            continue
        canonical = canonical_label(source_label)
        labels.append({"column": col_index + 1, "source_label": source_label, "field": canonical})
        header_cols.append((col_index, source_label, canonical))

    name_col = next(
        (col for col, _, canonical in header_cols if canonical in {"product_name", "model_name", "marketplace_id"}),
        0,
    )
    products = []
    for row_index, row in enumerate(rows[1:], start=2):
        if all(is_missing(cell) for cell in row):
            continue
        name = norm_text(row[name_col]) if name_col < len(row) else ""
        product = {
            "source_row": row_index,
            "product_name": name or f"Row {row_index}",
            "fields": {},
            "duplicate_fields": [],
        }
        for col_index, source_label, canonical in header_cols:
            value = row[col_index] if col_index < len(row) else ""
            _assign_field(product["fields"], product["duplicate_fields"], canonical, source_label, value)
        product["missing_fields"] = [
            field for field, payload in product["fields"].items() if payload.get("missing")
        ]
        if not product["duplicate_fields"]:
            product.pop("duplicate_fields")
        products.append(product)

    return {
        "source": matrix.source,
        "sheet": matrix.sheet,
        "orientation": "rows",
        "category_guess": detect_category(rows),
        "platforms_detected": detect_platforms(rows),
        "row_count": len(rows),
        "product_count": len(products),
        "fields": labels,
        "products": products,
    }


def extract_products(matrix: Matrix, orientation: str = "auto") -> dict[str, Any]:
    rows = matrix.rows
    if not rows:
        return {
            "source": matrix.source,
            "sheet": matrix.sheet,
            "orientation": "empty",
            "category_guess": "general_3c",
            "platforms_detected": [],
            "row_count": 0,
            "product_count": 0,
            "fields": [],
            "products": [],
        }
    resolved = detect_orientation(rows) if orientation == "auto" else orientation
    if resolved == "rows":
        return _extract_products_rows(matrix)
    return _extract_products_columns(matrix)


def summarize(results: list[dict[str, Any]]) -> dict[str, Any]:
    all_fields: dict[str, int] = {}
    for result in results:
        for field in result["fields"]:
            all_fields[field["field"]] = all_fields.get(field["field"], 0) + 1
    return {
        "files": len({result["source"] for result in results}),
        "sheets": len(results),
        "categories": sorted({result["category_guess"] for result in results}),
        "total_products": sum(result["product_count"] for result in results),
        "field_frequency": dict(sorted(all_fields.items())),
        "results": results,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", help="Spreadsheet files to inspect (.xlsx, .csv, .tsv)")
    parser.add_argument("--sheet", help="Optional Excel sheet name (defaults to inspecting all non-empty sheets)")
    parser.add_argument(
        "--orientation",
        choices=("auto", "columns", "rows"),
        default="auto",
        help="Matrix layout: products as columns, products as rows, or auto-detect (default)",
    )
    parser.add_argument("--out", help="Optional JSON output path")
    parser.add_argument("--verbose", action="store_true", help="Print full JSON to stdout even when --out is provided")
    args = parser.parse_args()

    results = []
    for path in args.files:
        for matrix in read_matrices(path, sheet_name=args.sheet):
            results.append(extract_products(matrix, orientation=args.orientation))

    payload = summarize(results)
    text = json.dumps(payload, ensure_ascii=False, indent=2, default=str)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
        if args.verbose:
            print(text)
        else:
            compact = {
                "out": args.out,
                "files": payload["files"],
                "sheets": payload["sheets"],
                "categories": payload["categories"],
                "total_products": payload["total_products"],
                "orientations": [
                    {"source": r["source"], "sheet": r["sheet"], "orientation": r["orientation"], "products": r["product_count"]}
                    for r in results
                ],
            }
            print(json.dumps(compact, ensure_ascii=False, indent=2))
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
