"""Validate that all n8n workflow JSON blueprints are well-formed."""

import json
from pathlib import Path
import sys


def validate_all(workflows_dir: Path) -> int:
    files = sorted(workflows_dir.glob("*.json"))
    if not files:
        print("No workflow JSON files found.", file=sys.stderr)
        return 1

    for path in files:
        data = json.loads(path.read_text(encoding="utf-8"))
        for key in ("name", "nodes", "connections"):
            if key not in data:
                raise ValueError(f"{path.name} missing required key: {key}")
        node_names = {node["name"] for node in data["nodes"]}
        for source, targets in data["connections"].items():
            if source not in node_names:
                raise ValueError(f"{path.name} connection references unknown node: {source}")
            for branch in targets.get("main", []):
                for edge in branch:
                    if edge["node"] not in node_names:
                        raise ValueError(
                            f"{path.name} edge references unknown node: {edge['node']}"
                        )
        print(f"OK: {path.name} ({len(data['nodes'])} nodes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(validate_all(Path(__file__).resolve().parent.parent / "workflows"))
