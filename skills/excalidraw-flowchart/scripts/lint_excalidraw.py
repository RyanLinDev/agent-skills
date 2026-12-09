#!/usr/bin/env python3
"""Check an Excalidraw file against the dark flowchart spec.

Usage:
    python lint_excalidraw.py <file.excalidraw|file.md> [--all] [--limit N]

Reads a plain .excalidraw JSON file, or an Obsidian Excalidraw .md that
embeds the drawing in a fenced json block. Prints one line per violation:
    R2 | node_pchg | fontSize 11.98 | use 12/16/20/28/36/60
Exit code 0 when clean, 1 when there are violations, 2 when unreadable.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

BG = "#121212"
INK = "#e6e6e6"
MUTED = "#9a9a9a"

TEXT_COLORS = {INK, MUTED, "#b2f2bb", "#ffc9c9", "#a5d8ff", "#d0bfff", "#ffec99", "#99e9f2"}
STROKES = {"#2e2e2e", "#37b24d", "#e03131", "#1971c2", "#7048e8", "#ff6b6b", "#f08c00", "#0c8599"}
LINE_COLORS = STROKES | {INK, MUTED}
FILLS = {"transparent", "#1a1a1a", "#12291a", "#2b1414", "#101f33", "#1e1633", "#2e1616", "#2b2410", "#0c2b2e"}
FONT_SIZES = {12, 16, 20, 28, 36, 60}
STROKE_WIDTHS = {1, 2, 4, 8}
SYMBOLS = set("+-*/=<>%()[]{},.:;!?|~^×÷≥≤±·→←↑↓—…，。：；、（）【】《》")

RULE_NAMES = {
    "R1": "palette",
    "R2": "font sizes",
    "R3": "single characters",
    "R4": "unbound text",
    "R5": "nested frames",
    "R6": "unbound arrows",
    "R7": "stroke widths",
    "R8": "text roughness",
    "R9": "fill styles",
    "R10": "outside frames",
    "R11": "node padding",
    "R12": "cross-frame arrows",
    "R13": "arrow widths",
}


def load_elements(path: Path) -> tuple[dict, list[dict]]:
    raw = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".md":
        for block in re.findall(r"```json\s*\n(.*?)\n```", raw, re.S):
            try:
                data = json.loads(block)
            except json.JSONDecodeError:
                continue
            if data.get("type") == "excalidraw":
                return data, data.get("elements", [])
        raise ValueError("no excalidraw json block found in markdown")
    data = json.loads(raw)
    return data, data.get("elements", [])


def is_free(elem: dict) -> bool:
    return (elem.get("customData") or {}).get("role") == "free"


def role(elem: dict) -> str:
    return (elem.get("customData") or {}).get("role") or ""


def bounds(elem: dict) -> tuple[float, float, float, float]:
    return (elem["x"], elem["y"], elem["x"] + elem.get("width", 0), elem["y"] + elem.get("height", 0))


def contains(outer: dict, inner: dict) -> bool:
    ox1, oy1, ox2, oy2 = bounds(outer)
    ix1, iy1, ix2, iy2 = bounds(inner)
    return ix1 >= ox1 and iy1 >= oy1 and ix2 <= ox2 and iy2 <= oy2


def estimate_text_width(text: str, size: float) -> float:
    """Rough advance width: CJK is 1em, latin averages ~0.55em."""
    return sum(size * (1.0 if ord(ch) > 0x2E80 else 0.55) for ch in text)


def check(elements: list[dict]) -> list[tuple[str, str, str, str]]:
    live = [e for e in elements if not e.get("isDeleted")]
    byid = {e.get("id"): e for e in live}
    frames = [e for e in live if e.get("type") == "frame"]
    text_of = {
        e.get("containerId"): e
        for e in live
        if e.get("type") == "text" and e.get("containerId")
    }
    out: list[tuple[str, str, str, str]] = []

    for e in live:
        eid, etype = e.get("id", "?"), e.get("type", "?")

        if etype != "frame":
            stroke = (e.get("strokeColor") or "").lower()
            fill = (e.get("backgroundColor") or "").lower()
            if etype == "text":
                if stroke and stroke not in TEXT_COLORS:
                    out.append(("R1", eid, f"text color {stroke}", "use #e6e6e6/#9a9a9a or a semantic text color"))
                if fill not in ("transparent", ""):
                    out.append(("R1", eid, f"text has a fill {fill}", "text backgroundColor must be transparent"))
            else:
                allowed = LINE_COLORS if etype in ("arrow", "line") else STROKES
                if stroke and stroke not in allowed:
                    out.append(("R1", eid, f"stroke color {stroke}", "use #2e2e2e or a semantic stroke color"))
                if fill not in FILLS:
                    out.append(("R1", eid, f"fill color {fill}", "use transparent or a semantic fill"))

        if etype == "text":
            size = e.get("fontSize", 0)
            if abs(size - round(size)) > 0.05 or round(size) not in FONT_SIZES:
                out.append(("R2", eid, f"fontSize {size}", "use 12/16/20/28/36/60"))

            text = (e.get("text") or "").strip()
            host = byid.get(e.get("containerId") or "")
            is_branch_label = host is not None and host.get("type") == "arrow"
            if len(text) == 1 and not is_branch_label and not (text.isdigit() or text in SYMBOLS):
                out.append(("R3", eid, f"single character {text!r}", "merge with neighbouring text"))

            if not e.get("containerId") and size > 16 and not is_free(e):
                out.append(("R4", eid, f"not bound to a container ({text[:12]!r})", "set containerId or drop to 12/16 notes"))

            if e.get("roughness") not in (0, None):
                out.append(("R8", eid, f"roughness {e.get('roughness')}", "text must be roughness 0"))

        if etype == "arrow" and not is_free(e):
            sb, eb = e.get("startBinding") or {}, e.get("endBinding") or {}
            if not sb.get("elementId") or not eb.get("elementId"):
                out.append(("R6", eid, "arrow end not bound", "add startBinding/endBinding and register in both containers"))
            else:
                src = byid.get(sb["elementId"]) or {}
                dst = byid.get(eb["elementId"]) or {}
                if src.get("frameId") != dst.get("frameId"):
                    if not e.get("elbowed"):
                        out.append(("R12", eid, "cross-frame arrow has no corner", "set elbowed and bake corner points"))
                    if e.get("strokeStyle") != "dashed":
                        out.append(("R12", eid, "cross-frame arrow is solid", "use dashed"))
                    if not text_of.get(eid):
                        out.append(("R12", eid, "cross-frame arrow has no label", "bind a text label"))

        if etype in ("rectangle", "ellipse"):
            label = text_of.get(eid)
            if label and (label.get("text") or "").strip():
                tw = max(
                    estimate_text_width(line, label.get("fontSize", 20))
                    for line in label["text"].split("\n")
                )
                slack = e.get("width", 0) - tw
                if slack > 100:
                    out.append(("R11", eid, f"{slack:.0f}px empty width around {label['text'][:16]!r}", "width = text + ~60"))

        if e.get("strokeWidth") not in STROKE_WIDTHS and e.get("strokeWidth") is not None:
            out.append(("R7", eid, f"strokeWidth {e.get('strokeWidth')}", "use 1/2/4/8"))

        if etype in ("rectangle", "diamond", "ellipse") and e.get("fillStyle") not in ("solid", None):
            if role(e) != "hardware":
                out.append(("R9", eid, f"fillStyle {e.get('fillStyle')}", "use solid (tag hardware regions role=hardware)"))

        if etype != "frame" and not e.get("frameId") and role(e) != "outside":
            out.append(("R10", eid, "outside every frame", "assign to a section or tag customData.role=outside"))

    for frame in frames:
        parents = [f for f in frames if f is not frame and contains(f, frame)]
        if len(parents) > 1 or (parents and "hardware" not in (frame.get("name") or "").lower()):
            out.append(("R5", frame.get("id", "?"), f"frame nested {len(parents)} deep", "flatten; only hardware regions may nest once"))

    heavy = [e for e in live if e.get("type") == "arrow" and e.get("strokeWidth") == 8]
    for e in heavy[1:]:
        out.append(("R13", e["id"], "second 8px arrow", "keep one emphasis chain or drop to 4px"))

    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="Lint an Excalidraw file against the dark flowchart spec.")
    ap.add_argument("file", type=Path)
    ap.add_argument("--all", action="store_true", help="print every violation")
    ap.add_argument("--limit", type=int, default=20, help="violations per rule (default 20)")
    args = ap.parse_args()

    try:
        data, elements = load_elements(args.file)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"cannot read {args.file}: {exc}", file=sys.stderr)
        return 2

    violations = check(elements)
    counts: dict[str, int] = {}
    for rid, *_ in violations:
        counts[rid] = counts.get(rid, 0) + 1

    canvas = (data.get("appState") or {}).get("viewBackgroundColor", "")
    print(f"{args.file.name}: {len(elements)} elements, background {canvas or '(unset)'}")
    if canvas.lower() != BG:
        print(f"  R0 | appState | viewBackgroundColor {canvas or '(unset)'} | use {BG}")

    if not violations:
        print("  clean")
        return 0 if canvas.lower() == BG else 1

    for rid in RULE_NAMES:
        items = [v for v in violations if v[0] == rid]
        if not items:
            continue
        print(f"\n{rid} {RULE_NAMES[rid]} · {len(items)}")
        shown = items if args.all else items[: args.limit]
        for _, eid, problem, fix in shown:
            print(f"  {rid} | {eid} | {problem} | {fix}")
        if len(items) > len(shown):
            print(f"  … {len(items) - len(shown)} more with --all")

    print("\ntotal", sum(counts.values()), "violations")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
