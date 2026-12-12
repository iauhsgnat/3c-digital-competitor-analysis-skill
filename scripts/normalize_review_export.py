#!/usr/bin/env python3
"""Normalize review/comment exports without inventing fields or retaining profiles."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from audit_review_corpus import (
    ALIASES,
    canonicalize,
    dedup_key,
    is_present,
    load_inputs,
    merge_duplicates,
    normalized_key,
)


def _resolve_metadata(metadata: dict) -> tuple[dict, list[str]]:
    alias_to_field = {}
    for field, aliases in ALIASES.items():
        alias_to_field[normalized_key(field)] = field
        for alias in aliases:
            alias_to_field.setdefault(normalized_key(alias), field)
    resolved = {}
    ignored = []
    for key, value in metadata.items():
        if key in ALIASES:
            resolved[key] = value
        else:
            mapped = alias_to_field.get(normalized_key(key))
            if mapped:
                resolved.setdefault(mapped, value)
            else:
                ignored.append(str(key))
    return resolved, ignored


def normalize(rows, metadata, deduplicate: bool = False):
    resolved_metadata, _ = _resolve_metadata(metadata or {})
    canonical_rows = [canonicalize(raw) for raw in rows]
    if deduplicate:
        # Fill namespace-critical fallback metadata first (only when missing) so dedup keys align,
        # but preserve non-namespace metadata from duplicate captures before applying fallback metadata.
        namespace_keys = ("marketplace", "country_or_region", "feedback_type", "listing_id", "parent_listing_id", "content_id")
        prepped = []
        for record in canonical_rows:
            row = dict(record)
            for key in namespace_keys:
                if key in resolved_metadata and not is_present(row.get(key)):
                    row[key] = resolved_metadata[key]
            prepped.append(row)
        unique_rows, _, _ = merge_duplicates(prepped)
        deduped = []
        for idx, row in enumerate(unique_rows):
            row.pop("_dedup_key", None)
            for key, value in resolved_metadata.items():
                if key in row and not is_present(row[key]):
                    row[key] = value
            method, key = dedup_key(row, idx)
            row["record_key"] = key
            row["record_key_method"] = method
            deduped.append(row)
        return deduped

    normalized = []
    for index, record in enumerate(canonical_rows):
        for key, value in resolved_metadata.items():
            if key in record and not is_present(record[key]):
                record[key] = value
        method, key = dedup_key(record, index)
        record["record_key"] = key
        record["record_key_method"] = method
        normalized.append(record)
    return normalized


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+")
    parser.add_argument("--metadata", help="JSON object of verified fallback metadata.")
    parser.add_argument("--deduplicate", action="store_true", help="Merge duplicate records by record_key before writing.")
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    try:
        metadata = json.loads(Path(args.metadata).read_text(encoding="utf-8-sig")) if args.metadata else {}
        if not isinstance(metadata, dict):
            raise ValueError("metadata must be a JSON object")
        _, ignored_keys = _resolve_metadata(metadata)
        rows, _ = load_inputs(args.inputs, "auto")
        records = normalize(rows, metadata, deduplicate=args.deduplicate)
        Path(args.out).write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in records), encoding="utf-8")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    summary = {
        "raw_records": len(rows),
        "normalized_records": len(records),
        "unique_record_keys": len({row["record_key"] for row in records}),
        "out": args.out,
    }
    if ignored_keys:
        summary["ignored_metadata_keys"] = sorted(set(ignored_keys))
    print(json.dumps(summary, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
