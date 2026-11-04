#!/usr/bin/env python3
"""Normalize review/comment exports without inventing fields or retaining profiles."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from audit_review_corpus import canonicalize, dedup_key, is_present, load_inputs


def normalize(rows, metadata):
    normalized = []
    for index, raw in enumerate(rows):
        record = canonicalize(raw)
        for key, value in metadata.items():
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
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    try:
        metadata = json.loads(Path(args.metadata).read_text(encoding="utf-8-sig")) if args.metadata else {}
        if not isinstance(metadata, dict):
            raise ValueError("metadata must be a JSON object")
        rows, _ = load_inputs(args.inputs, "auto")
        records = normalize(rows, metadata)
        Path(args.out).write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in records), encoding="utf-8")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps({"raw_records": len(rows), "normalized_records": len(records), "out": args.out}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
