#!/usr/bin/env python3
"""Deterministically render dual-polarity HTML word clouds + evidence tables from build_review_terms.py output."""
from __future__ import annotations

import argparse
import html
import json
from pathlib import Path
from typing import Any


STYLE_BLOCK = """<style>
.wc-section{font-family:system-ui,-apple-system,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;color:#111827;margin:1.5rem 0}
.wc-caption{font-size:.875rem;color:#4b5563;margin:0 0 1rem;line-height:1.5}
.wc-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1rem;margin-bottom:1.25rem}
.wc-panel{border:1px solid #e5e7eb;border-radius:10px;padding:1rem 1.1rem;background:#ffffff;break-inside:avoid}
.wc-panel--pos{border-top:3px solid #0f766e}
.wc-panel--neg{border-top:3px solid #b91c1c}
.wc-panel h4{margin:0 0 .75rem;font-size:.95rem;font-weight:600;color:#111827}
.wc-cloud{display:flex;flex-wrap:wrap;align-items:baseline;gap:.45rem .85rem;line-height:1.35}
.wc-term{display:inline-block;letter-spacing:0;white-space:normal;word-break:break-word;font-weight:600}
.wc-term--pos{color:#0f766e}
.wc-term--neg{color:#b91c1c}
.wc-term-sub{font-size:.75rem;font-weight:400;color:#6b7280;margin-left:.2rem}
.wc-table-wrap{overflow-x:auto;margin-top:.75rem}
.wc-table{width:100%;border-collapse:collapse;font-size:.875rem}
.wc-table th,.wc-table td{border-bottom:1px solid #e5e7eb;padding:.45rem .6rem;text-align:left;vertical-align:top}
.wc-table th{background:#f9fafb;font-weight:600;color:#374151}
.wc-num{text-align:right;font-variant-numeric:tabular-nums}
.wc-notice{border-left:3px solid #d97706;background:#fffbeb;padding:.75rem 1rem;font-size:.875rem;color:#78350f;border-radius:4px}
@media (max-width:720px){.wc-grid{grid-template-columns:1fr}.wc-term{font-size:calc(var(--wc-px, 16px) * 0.78) !important}}
@media print{.wc-panel{box-shadow:none;border-color:#d1d5db}.wc-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
</style>"""


def _font_px(weight: float, min_px: int = 14, max_px: int = 42) -> int:
    clamped = max(0.0, min(1.0, float(weight)))
    return int(round(min_px + (max_px - min_px) * clamped))


def _pct(value: float) -> str:
    return f"{value * 100:.1f}%"


def _render_cloud_terms(terms: list[dict[str, Any]], polarity: str, translations: dict[str, str], max_terms: int) -> str:
    filtered = [t for t in terms if t.get("polarity") == polarity][:max_terms]
    if not filtered:
        return '<p class="wc-caption">该极性下暂无达到展示条件的已编码短语。</p>'
    css_cls = "wc-term--pos" if polarity == "positive" else "wc-term--neg"
    spans = []
    for item in filtered:
        phrase = str(item["term"])
        px = _font_px(item.get("display_weight", 0.0))
        share = item.get("mention_share", item.get("balanced_share", 0.0))
        zh = translations.get(phrase) or translations.get(phrase.casefold())
        title_attr = f"{phrase} ({zh}) · {_pct(share)}" if zh else f"{phrase} · {_pct(share)}"
        sub = f'<span class="wc-term-sub">({html.escape(zh)})</span>' if zh and zh != phrase else ""
        spans.append(
            f'<span class="wc-term {css_cls}" style="font-size:{px}px;--wc-px:{px}px" '
            f'title="{html.escape(title_attr)}">{html.escape(phrase)}{sub}</span>'
        )
    return '<div class="wc-cloud">' + "".join(spans) + "</div>"


def render_group_html(
    group: dict[str, Any],
    translations: dict[str, str] | None = None,
    period: str | None = None,
    max_terms: int = 30,
) -> str:
    translations = translations or {}
    gate = group.get("word_cloud_gate") or {}
    coded_n = int(group.get("coded_n") or 0)
    marketplace = group.get("marketplace") or "未披露平台"
    product = group.get("product_key") or "未披露型号"
    pop = group.get("feedback_type") or "unknown"
    store_country = group.get("country_or_region") or "未知站点国"
    origin = group.get("review_origin_country")
    scope_parts = [f"{marketplace} / {pop}", f"站点 {store_country}"]
    if origin and origin != store_country:
        scope_parts.append(f"评价来源国 {origin}")
    if period:
        scope_parts.append(period)
    scope_parts.append(f"编码样本 n={coded_n}")
    scope_parts.append("独立评论提及占比（正负分轴开方缩放）")
    if gate.get("mode") == "exploratory":
        scope_parts.append("探索样本（n=20-49，不用于强结论）")

    caption = " · ".join(scope_parts)
    heading = f"{html.escape(str(product))} — 评价词云与主题证据"

    if not gate.get("allowed") or coded_n < 20:
        return (
            f'<section class="wc-section" data-product="{html.escape(str(product))}">'
            f"<h3>{heading}</h3>"
            f'<p class="wc-caption">{html.escape(caption)}</p>'
            f'<div class="wc-notice">样本未通过统计词云准入门槛（coded_n={coded_n}，gate={html.escape(str(gate.get("mode") or "blocked"))}），'
            f"按规范不输出统计词云；仅可在正文中引用少量原文观察或省略该模块。</div>"
            "</section>"
        )

    terms = group.get("terms") or []
    pos_cloud = _render_cloud_terms(terms, "positive", translations, max_terms)
    neg_cloud = _render_cloud_terms(terms, "negative", translations, max_terms)

    rows_html = []
    for item in terms[:max_terms]:
        phrase = str(item["term"])
        zh = translations.get(phrase) or translations.get(phrase.casefold()) or "—"
        pol_label = {"positive": "正向", "negative": "负向", "neutral": "中性"}.get(item["polarity"], item["polarity"])
        rows_html.append(
            "<tr>"
            f"<td>{html.escape(phrase)}</td>"
            f"<td>{html.escape(str(zh))}</td>"
            f"<td>{html.escape(pol_label)}</td>"
            f"<td>{html.escape(str(item.get('aspect') or 'uncoded'))}</td>"
            f'<td class="wc-num">{int(item.get("unique_reviews", 0))}</td>'
            f'<td class="wc-num">{_pct(float(item.get("mention_share", 0.0)))}</td>'
            "</tr>"
        )

    aspect_html = ""
    aspects = group.get("aspect_summary") or []
    if aspects:
        aspect_rows = "".join(
            "<tr>"
            f"<td>{html.escape(str(a['aspect']))}</td>"
            f'<td class="wc-num">{int(a["unique_mentions"])}</td>'
            f'<td class="wc-num">{_pct(float(a["mention_share"]))}</td>'
            f'<td class="wc-num">{int(a["positive_reviews"])}</td>'
            f'<td class="wc-num">{int(a["neutral_reviews"])}</td>'
            f'<td class="wc-num">{int(a["negative_reviews"])}</td>'
            "</tr>"
            for a in aspects
        )
        aspect_html = (
            '<div class="wc-table-wrap"><table class="wc-table">'
            "<thead><tr><th>主题维度</th><th class=\"wc-num\">独立提及数</th><th class=\"wc-num\">占比</th>"
            "<th class=\"wc-num\">正向</th><th class=\"wc-num\">中性</th><th class=\"wc-num\">负向</th></tr></thead>"
            f"<tbody>{aspect_rows}</tbody></table></div>"
        )

    return (
        f'<section class="wc-section" data-product="{html.escape(str(product))}">'
        f"<h3>{heading}</h3>"
        f'<p class="wc-caption">{html.escape(caption)}</p>'
        '<div class="wc-grid">'
        f'<div class="wc-panel wc-panel--pos"><h4>正向购买触发词云</h4>{pos_cloud}</div>'
        f'<div class="wc-panel wc-panel--neg"><h4>负向痛点词云</h4>{neg_cloud}</div>'
        "</div>"
        f"{aspect_html}"
        '<div class="wc-table-wrap"><table class="wc-table">'
        "<thead><tr><th>原语言短语</th><th>中文释义</th><th>极性</th><th>维度</th>"
        '<th class="wc-num">独立评论数</th><th class="wc-num">提及占比</th></tr></thead>'
        f'<tbody>{"".join(rows_html)}</tbody></table></div>'
        "</section>"
    )


def render_document(
    payload: dict[str, Any],
    translations: dict[str, str] | None = None,
    period: str | None = None,
    max_terms: int = 30,
    standalone: bool = False,
) -> str:
    sections = [
        render_group_html(group, translations=translations, period=period, max_terms=max_terms)
        for group in payload.get("groups", [])
    ]
    body = STYLE_BLOCK + "\n" + "\n".join(sections)
    if not standalone:
        return body
    return (
        "<!doctype html>\n<html lang=\"zh-CN\">\n<head>\n"
        '<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
        "<title>3C 评价词云预览</title>\n</head>\n<body>\n"
        f"{body}\n</body>\n</html>\n"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="Path to wordcloud-data.json produced by build_review_terms.py")
    parser.add_argument("--translations", help="Optional JSON object mapping original phrases to Chinese meanings")
    parser.add_argument("--period", help="Compact review period label for the caption (e.g., '2026-01~2026-10')")
    parser.add_argument("--max-terms", type=int, default=30, help="Maximum terms per polarity cloud (default: 30)")
    parser.add_argument("--standalone", action="store_true", help="Wrap output as a full standalone HTML document")
    parser.add_argument("--out", required=True, help="Output HTML file path")
    args = parser.parse_args()

    payload = json.loads(Path(args.input).read_text(encoding="utf-8-sig"))
    translations = (
        json.loads(Path(args.translations).read_text(encoding="utf-8-sig"))
        if args.translations
        else {}
    )
    if not isinstance(translations, dict):
        parser.error("--translations must be a JSON object")

    html_output = render_document(
        payload,
        translations=translations,
        period=args.period,
        max_terms=max(1, args.max_terms),
        standalone=args.standalone,
    )
    Path(args.out).write_text(html_output, encoding="utf-8")
    rendered_groups = len(payload.get("groups", []))
    allowed_groups = sum(1 for g in payload.get("groups", []) if (g.get("word_cloud_gate") or {}).get("allowed"))
    print(json.dumps({"groups": rendered_groups, "clouds_rendered": allowed_groups, "out": args.out}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
