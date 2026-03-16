#!/usr/bin/env python3
"""Diff two JSON structures showing added/removed/changed keys."""
import json, argparse
def diff(a, b, path=""):
    changes = []
    if isinstance(a, dict) and isinstance(b, dict):
        for k in set(list(a.keys()) + list(b.keys())):
            p = f"{path}.{k}" if path else k
            if k not in a: changes.append(f"+ {p}: {json.dumps(b[k])}")
            elif k not in b: changes.append(f"- {p}: {json.dumps(a[k])}")
            else: changes.extend(diff(a[k], b[k], p))
    elif isinstance(a, list) and isinstance(b, list):
        for i in range(max(len(a), len(b))):
            p = f"{path}[{i}]"
            if i >= len(a): changes.append(f"+ {p}: {json.dumps(b[i])}")
            elif i >= len(b): changes.append(f"- {p}: {json.dumps(a[i])}")
            else: changes.extend(diff(a[i], b[i], p))
    elif a != b: changes.append(f"~ {path}: {json.dumps(a)} -> {json.dumps(b)}")
    return changes
def main():
    p = argparse.ArgumentParser(); p.add_argument("file1"); p.add_argument("file2")
    a = p.parse_args()
    for c in diff(json.load(open(a.file1)), json.load(open(a.file2))): print(c)
if __name__ == "__main__": main()
