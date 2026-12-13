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
PLATES = (
    "01-careerpilot.webp",
    "02-equitytrace.webp",
    "03-react.webp",
    "04-strikecaller.webp",
    "05-system-down-simulator.webp",
    "06-pagepulse.webp",
    "07-integrationlab.webp",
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

    for project, plate in zip(PROJECTS, PLATES):
        path = ROOT / "assets" / "plates" / plate
        if f"./assets/plates/{plate}" not in md:
            errors.append(f"README missing WebP plate for {project}: {plate}")
        if not path.is_file():
            errors.append(f"Missing optimized plate: assets/plates/{plate}")
        elif path.stat().st_size > 50_000:
            errors.append(f"Plate is larger than 50 KB: {plate}")
        if f"https://github.com/ManpreetS2/{project}" not in md:
            errors.append(f"README missing repository link for {project}")

    for link in REQUIRED_LINKS:
        if link not in md:
            errors.append(f"README missing verified link: {link}")

    for name in (
        "hero-desktop-dark.svg", "hero-desktop-light.svg",
        "hero-mobile-dark.svg", "hero-mobile-light.svg",
        "telemetry-desktop-dark.svg", "telemetry-desktop-light.svg",
        "telemetry-mobile-dark.svg", "telemetry-mobile-light.svg",
    ):
        text = (ROOT / "assets" / name).read_text(encoding="utf-8")
        if "infinite" not in text:
            errors.append(f"Live SVG has no continuous animation: {name}")
    for path in sorted((ROOT / "assets").glob("*-static-*.svg")):
        text = path.read_text(encoding="utf-8")
        if "@keyframes" in text or "animation:" in text:
            errors.append(f"Static motion fallback still animates: {path.name}")

    if errors:
        print("FAIL")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"PASS: {len(local_refs)} README assets resolve; 7 WebP plates are <=50 KB")
    print("PASS: 7 project links, 5 restored links, responsive dark/light/mobile/reduced-motion sources")
    print("PASS: animated SVGs loop continuously; static fallbacks contain no animation")
    print("PASS: no script, data URI, inline styles, or public PNG master references")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
