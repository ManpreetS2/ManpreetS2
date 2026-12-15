#!/usr/bin/env python3
"""Check the Quiet Sovereign Archive README and local profile assets offline."""
from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
PROJECTS = (
    "CareerPilot",
    "EquityTrace",
    "R.E.A.C.T",
    "StrikeCaller",
    "System-Down-Simulator",
    "PagePulse",
    "IntegrationLab",
)
PROJECT_ASSETS = (
    "01-careerpilot",
    "02-equitytrace",
    "03-react",
    "04-strikecaller",
    "05-system-down-simulator",
    "06-pagepulse",
    "07-integrationlab",
)
REQUIRED_LINKS = (
    "https://www.linkedin.com/in/manpreet-singh-1018b3299/",
    "mailto:manpreetsm2@gmail.com",
    "https://github.com/ManpreetS2/CareerPilot/blob/main/docs/showcase/video/careerpilot-demo.mp4",
    "https://manpreets2.github.io/StrikeCaller/",
    "https://manpreets2.github.io/System-Down-Simulator/",
)


def main() -> int:
    md = README.read_text(encoding="utf-8")
    errors: list[str] = []

    for pattern, message in (
        (r"<script\b", "README contains script markup"),
        (r"data:image", "README contains a base64 data image"),
        (r"\sstyle\s*=", "README contains an inline style attribute"),
        (r"assets/masters|\.png(?:[\" )]|$)", "README references a PNG master"),
    ):
        if re.search(pattern, md, re.IGNORECASE):
            errors.append(message)

    local_refs = sorted(set(re.findall(r'(?:src|srcset)="(\.?/?assets/[^\"]+)"', md)))
    for raw in local_refs:
        rel = raw.removeprefix("./")
        path = ROOT / rel
        if not path.is_file():
            errors.append(f"Missing README asset: {rel}")
        elif path.suffix == ".svg":
            try:
                tree = ET.parse(path)
                if not tree.getroot().attrib.get("viewBox"):
                    errors.append(f"SVG missing viewBox: {rel}")
                if "<script" in path.read_text(encoding="utf-8").lower():
                    errors.append(f"SVG contains script markup: {rel}")
            except ET.ParseError as exc:
                errors.append(f"Invalid SVG XML {rel}: {exc}")

    if md.count("<picture>") < 3:
        errors.append("Expected responsive picture elements for hero, telemetry, and tech strip")
    for token in ("prefers-color-scheme: dark", "prefers-color-scheme: light", "prefers-reduced-motion: reduce", "max-width: 600px"):
        if token not in md:
            errors.append(f"Missing responsive mode: {token}")

    expected_rows = ((537, 269), (403, 403), (267, 267, 268))
    row_pattern = re.compile(r"<!-- Row [123]:.*?-->(.*?)</div>", re.DOTALL)
    rendered_rows = row_pattern.findall(md)
    if len(rendered_rows) != 3:
        errors.append(f"Expected three explicit bento rows, found {len(rendered_rows)}")
    else:
        for idx, (row, expected) in enumerate(zip(rendered_rows, expected_rows), start=1):
            widths = tuple(int(value) for value in re.findall(r"<img\b[^>]*\bwidth=\"(\d+)\"", row))
            if widths != expected:
                errors.append(f"Bento row {idx} widths differ from the shared grid: {widths}")
            actual = sum(widths) + 4.2 * max(0, len(widths) - 1)
            if widths and abs(actual - 810) > 1:
                errors.append(f"Bento row {idx} measures {actual:.1f}px, expected 810px")

    expected_tech = {"Python", "TypeScript", "React", "FastAPI", "Node.js", "SQL", "DuckDB", "SQLite", "Polars", "Vite"}
    for path in sorted((ROOT / "assets" / "tech").glob("tech-*.svg")):
        try:
            root = ET.parse(path).getroot()
        except ET.ParseError as exc:
            errors.append(f"Invalid tech SVG {path.name}: {exc}")
            continue
        controls = [node for node in root.iter() if node.attrib.get("class") == "control"]
        labels = {node.text for node in root.iter() if node.tag.endswith("text") and node.text}
        circuits = [node for node in root.iter() if node.attrib.get("class") == "circuit"]
        if len(controls) != 10 or labels != expected_tech:
            errors.append(f"Tech SVG has inconsistent physical controls/labels: {path.name}")
        if len(circuits) != 1 or circuits[0].attrib.get("d", "").count("M") != 1:
            errors.append(f"Tech SVG circuit is not one continuous route: {path.name}")
        if any(node.tag.endswith("image") for node in root.iter()):
            errors.append(f"Tech SVG still layers labels on a photo image: {path.name}")
        view_box = root.attrib.get("viewBox", "")
        expected_box = "0 0 390 424" if "mobile" in path.name else "0 0 836 304"
        if view_box != expected_box:
            errors.append(f"Tech SVG dimensions differ from the shared grid: {path.name}")

    for project, slug in zip(PROJECTS, PROJECT_ASSETS):
        for theme in ("dark", "light"):
            filename = f"{slug}-{theme}.webp"
            path = ROOT / "assets" / "bento" / filename
            if f"./assets/bento/{filename}" not in md:
                errors.append(f"README missing {theme} card for {project}: {filename}")
            if not path.is_file():
                errors.append(f"Missing optimized card: assets/bento/{filename}")
            elif path.stat().st_size > 100_000:
                errors.append(f"Card is larger than 100 KB: {filename}")
            mobile_path = ROOT / "assets" / "bento" / "mobile" / filename
            if f"./assets/bento/mobile/{filename}" not in md:
                errors.append(f"README missing mobile {theme} card for {project}: {filename}")
            if not mobile_path.is_file():
                errors.append(f"Missing responsive card: assets/bento/mobile/{filename}")
            elif mobile_path.stat().st_size > 100_000:
                errors.append(f"Responsive card is larger than 100 KB: {filename}")
        if f"https://github.com/ManpreetS2/{project}" not in md:
            errors.append(f"README missing repository link for {project}")

    for link in REQUIRED_LINKS:
        if link not in md:
            errors.append(f"README missing verified link: {link}")

    for name in (
        "hero-desktop-dark.svg", "hero-desktop-light.svg",
        "hero-mobile-dark.svg", "hero-mobile-light.svg",
        "divider-systems-dark.svg", "divider-systems-light.svg",
        "divider-craft-dark.svg", "divider-craft-light.svg",
        "tech-desktop-dark.svg", "tech-desktop-light.svg",
        "tech-mobile-dark.svg", "tech-mobile-light.svg",
        "footer-dark.svg", "footer-light.svg",
    ):
        candidates = list((ROOT / "assets").rglob(name))
        if not candidates:
            errors.append(f"Missing animated source: {name}")
            continue
        text = candidates[0].read_text(encoding="utf-8")
        if "infinite" not in text:
            errors.append(f"Live SVG has no continuous animation: {name}")
    for path in sorted((ROOT / "assets").rglob("*-static-*.svg")):
        text = path.read_text(encoding="utf-8")
        if "@keyframes" in text or "animation:" in text:
            errors.append(f"Static motion fallback still animates: {path.name}")

    if errors:
        print("FAIL")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"PASS: {len(local_refs)} README assets resolve; 28 dark/light responsive WebP cards are <=100 KB")
    print("PASS: 7 project links, 5 restored links, responsive dark/light/mobile/reduced-motion sources")
    print("PASS: animated SVGs loop continuously; static fallbacks contain no animation")
    print("PASS: no script, data URI, inline styles, or public PNG master references")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
