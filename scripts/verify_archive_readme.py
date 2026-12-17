#!/usr/bin/env python3
"""Check the Quiet Sovereign Archive README and local profile assets offline."""
from __future__ import annotations

import base64
import hashlib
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
ORIGINAL_TRAY_SHA256 = {
    "dark": "4fb1b70bf241fa0ab9f6a4fb8cc7035984ce5b7f4a8e8e2d965832ca284baac4",
    "light": "6b8354e5fdccfd05ef7024563bf5950dc475bb4776dfa562075b8fda494e5da9",
}


def main() -> int:
    md = README.read_text(encoding="utf-8")
    if "assets/living/" in md:
        import verify_living  # validates the current design; legacy checks below remain available for archived READMEs
        return 0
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
    expected_trays = {f"tech-tray-{variant}-{theme}.svg" for variant in ("desktop", "mobile") for theme in ("dark", "light")}
    if "tech-index-" in md or "tray-original-" in md:
        errors.append("README still references superseded tray or separate-index assets")
    for filename in expected_trays:
        path = ROOT / "assets" / "tech" / filename
        if not path.is_file():
            errors.append(f"Missing technology tray: {filename}")
            continue
        try:
            root = ET.parse(path).getroot()
        except ET.ParseError as exc:
            errors.append(f"Invalid technology tray {filename}: {exc}")
            continue
        labels = {node.text for node in root.iter() if node.tag.endswith("text") and node.text}
        if labels != expected_tech:
            errors.append(f"Technology tray labels differ from expected list: {filename}")
        if root.attrib.get("viewBox") != "0 0 1120 510":
            errors.append(f"Technology tray viewBox differs from display artwork: {filename}")
        if len([node for node in root.iter() if node.tag.rsplit("}", 1)[-1] == "image"]) != 1:
            errors.append(f"Technology tray must contain exactly one display derivative: {filename}")
        if any(node.tag.rsplit("}", 1)[-1] in {"rect", "circle"} for node in root.iter()):
            errors.append(f"Technology tray contains added background geometry: {filename}")
        technology_groups = [node for node in root.iter() if node.attrib.get("id", "").startswith("technology-")]
        if len(technology_groups) != 10:
            errors.append(f"Technology tray must have ten transparent icon/name groups: {filename}")
        if "technology tray" not in " ".join(node.text or "" for node in root.iter()).lower():
            errors.append(f"Technology tray lacks accessible title: {filename}")
        href = next((node.attrib.get("href", "") for node in root.iter() if node.tag.rsplit("}", 1)[-1] == "image"), "")
        if not href.startswith("data:image/jpeg;base64,"):
            errors.append(f"Technology tray base is not embedded original JPEG: {filename}")
        else:
            embedded = base64.b64decode(href.split(",", 1)[1])
            theme = "dark" if filename.endswith("-dark.svg") else "light"
            expected_sha = ORIGINAL_TRAY_SHA256[theme]
            if hashlib.sha256(embedded).hexdigest() != expected_sha:
                errors.append(f"Embedded {theme} tray artwork changed: {filename}")

    for theme, expected_sha in ORIGINAL_TRAY_SHA256.items():
        original = ROOT / "assets" / "tech" / f"tray-original-{theme}.jpg"
        if not original.is_file() or hashlib.sha256(original.read_bytes()).hexdigest() != expected_sha:
            errors.append(f"Original {theme} tray artwork bytes changed or missing")

    footer = md[md.rfind("<p align=\"center\">"):]
    if (not footer or footer.count("<p align=\"center\">") != 1
            or footer.count("De Anza College → San José State University · 2027") != 1
            or footer.count("Software Systems · AI · Quantitative Research") != 1
            or "Manpreet Singh" in footer):
        errors.append("Footer must contain one education line and one expertise line, without a repeated identity")
    footer_links = ("GitHub</a>", "Repositories</a>", "LinkedIn</a>", "Email</a>")
    if not footer or any(footer.count(label) != 1 for label in footer_links):
        errors.append("Footer must contain one clean row with four destination links")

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
    print("PASS: ten transparent labels overlay byte-identical original tray JPEGs; footer has education, expertise, and one link row")
    print("PASS: animated SVGs loop continuously; static fallbacks contain no animation")
    print("PASS: no script, data URI, inline styles, or public PNG master references")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
