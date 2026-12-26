# Copyright (c) 2026 Intelligent Efficiency Team
# SPDX-License-Identifier: MIT
"""Compare or update the shared subset of the companion website's design tokens."""

import argparse
import json
from pathlib import Path

from .wbex_design import LIGHT_COLORS, PALETTES, RADIUS, SPACE, SIZE

PREVIEW = {
    "win": "background", "field": "panel", "input": "field", "text": "text",
    "sub": "muted", "edge": "border", "control": "button", "selected": "toggle_selected",
    "track": "toggle", "control-edge": "control_edge", "focus": "focus", "action": "accent",
}


def shared_tokens():
    shared = {mode: {key: palette[role] for key, role in PREVIEW.items()}
              for mode, palette in PALETTES.items()}
    shared["color"] = {key: LIGHT_COLORS[role] for key, role in {
        "canvas": "panel", "surface": "background", "ink": "text", "muted": "muted",
        "line": "border", "blue": "accent", "blue-hover": "primary_hover",
    }.items()}
    shared["radius"] = {key: str(RADIUS[role]) + "px" for key, role in {
        "radius-small": "thumb", "radius-control": "button", "radius-panel": "card",
    }.items()}
    shared["spacing"] = {f"space-{i}": f"{i * SPACE['unit']}px"
                         for i in (1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 16, 20, 24)}
    shared["size"] = {"field-pad": str(SIZE["button"][1]) + "px"}
    return shared


def sync(path, write=False):
    tokens = json.loads(path.read_text(encoding="utf-8"))
    changes = []
    for group, values in shared_tokens().items():
        for name, expected in values.items():
            if tokens[group].get(name) != expected:
                changes.append(f"{group}.{name}")
                tokens[group][name] = expected
    if changes and write:
        path.write_text(json.dumps(tokens, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return changes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("website", type=Path, help="Path to a local ACT WBEX website checkout")
    parser.add_argument("--write", action="store_true", help="Update only mapped token values")
    args = parser.parse_args()
    changes = sync(args.website / "design-tokens.json", args.write)
    if not changes:
        print("Shared design tokens match.")
        return 0
    print("Updated:" if args.write else "Differing tokens:", ", ".join(changes))
    return 0 if args.write else 1


if __name__ == "__main__":
    raise SystemExit(main())
