#!/usr/bin/env python3
"""Read a Parallax coverage record and report structural gaps. Python 3.9+."""

import argparse
import json
import sys
from graphlib import CycleError, TopologicalSorter
from pathlib import Path


TEXT_FIELDS = ("id", "promise", "evidence", "decision", "check", "fallback")
STATES = ("planned", "passed", "failed", "blocked")
ALLOWED = set(TEXT_FIELDS) | {"state", "depends_on", "result"}


def unique_fields(pairs):
    record = {}
    for name, value in pairs:
        if name in record:
            raise ValueError(f"Duplicate JSON field {name!r}")
        record[name] = value
    return record


def filled(value):
    return isinstance(value, str) and bool(value.strip())


def load_items(path):
    data = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_fields)
    if not isinstance(data, list) or not data:
        raise ValueError("Expected a nonempty JSON array of coverage items")
    items = {}
    for index, row in enumerate(data, 1):
        if not isinstance(row, dict):
            raise ValueError(f"Item {index} must be an object")
        unknown = sorted(set(row) - ALLOWED)
        if unknown:
            raise ValueError(f"Item {index} has unknown fields {unknown}")
        missing = [key for key in TEXT_FIELDS if not filled(row.get(key))]
        if missing:
            raise ValueError(f"Item {index} needs text for {', '.join(missing)}")
        key = row["id"]
        if key in items or any(ch.isspace() for ch in key):
            raise ValueError(f"Duplicate ID or whitespace in ID {key!r}")
        state = row.get("state")
        if state not in STATES:
            raise ValueError(f"{key} needs a state from {', '.join(STATES)}")
        if state != "planned" and not filled(row.get("result")):
            raise ValueError(f"{key} needs an observed result or a blocking reason")
        if state == "planned" and "result" in row:
            raise ValueError(f"{key} is planned. Omit result until checked or blocked")
        deps = row.get("depends_on", [])
        if not isinstance(deps, list) or not all(filled(dep) for dep in deps):
            raise ValueError(f"{key} depends_on must be a list of IDs")
        if len(set(deps)) != len(deps):
            raise ValueError(f"{key} has a repeated dependency")
        items[key] = row
    return items


def inspect(items, plan, changed):
    graph = {key: row.get("depends_on", []) for key, row in items.items()}
    referenced = {dep for deps in graph.values() for dep in deps}
    unknown = (referenced | set(changed)) - set(items)
    if unknown:
        raise ValueError(f"Unknown IDs {sorted(unknown)}")
    try:
        order = list(TopologicalSorter(graph).static_order())
    except CycleError as exc:
        raise ValueError("Dependency cycle " + " -> ".join(exc.args[1])) from exc

    unresolved = set()
    for key in order:
        state = items[key]["state"]
        reasons = []
        if key in changed:
            reasons.append("input changed, recheck this item")
        waiting = [dep for dep in graph[key] if dep in unresolved]
        if waiting:
            reasons.append("recheck after " + ", ".join(waiting))
        if state in ("failed", "blocked"):
            reasons.append(state)
        elif state == "planned" and not plan:
            reasons.append("check has not run")
        if reasons:
            unresolved.add(key)
            print(f"{key} | " + " | ".join(reasons))

    kind = "Plan" if plan else "Delivery"
    print(f"{kind} record | {len(items)} items | {len(unresolved)} need attention")
    print("Record only. Inspect the actual work, evidence and tests independently.")
    return 1 if unresolved else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path, help="UTF-8 JSON array of coverage items")
    parser.add_argument("--plan", action="store_true", help="Accept planned checks")
    parser.add_argument("--changed", action="append", default=[], metavar="ID",
                        help="Mark this item and all dependents for recheck. Repeat as needed.")
    args = parser.parse_args()
    try:
        return inspect(load_items(args.record), args.plan, args.changed)
    except (OSError, ValueError, RecursionError) as exc:
        print(f"Invalid record | {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
