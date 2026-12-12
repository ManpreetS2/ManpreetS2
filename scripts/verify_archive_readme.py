#!/usr/bin/env python3
"""
Verify ManpreetS2 Engineering Archive README (Final Layout Pass),
assets, mobile/desktop SVGs, tech strips, GitHub GFM sanitization, and links.
"""

from __future__ import annotations

import json
import re
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"


def check_local_assets(md: str) -> list[str]:
    errors: list[str] = []
    paths = sorted(set(re.findall(r'(?:src|srcset)="(\.?/?assets/[^"]+)"', md)))
    if not paths:
        return ["No local assets referenced in README.md"]
    for raw_rel in paths:
        rel = raw_rel.lstrip("./")
        p = ROOT / rel
        if not p.is_file():
            errors.append(f"Missing local asset: {rel}")
            continue
        if p.suffix == ".svg":
            try:
                tree = ET.parse(p)
                root_el = tree.getroot()
                if not root_el.attrib.get("viewBox"):
                    errors.append(f"SVG missing viewBox: {rel}")
                if "<script" in p.read_text(encoding="utf-8").lower():
                    errors.append(f"SVG contains <script>: {rel}")
            except ET.ParseError as exc:
                errors.append(f"Invalid SVG XML ({rel}): {exc}")
    print(f"[assets] Verified {len(paths)} local <picture>/<img> asset files")
    return errors


def check_forbidden_gfm_constructs(md: str) -> list[str]:
    errors: list[str] = []
    checks = [
        (r"<script\b", "Contains <script>"),
        (r"<style\b", "Contains <style>"),
        (r"<svg\b", "Contains inline <svg>"),
        (r"\bstyle\s*=", "Contains style= attribute"),
        (r"\bclass\s*=", "Contains class= attribute"),
        (r"\btarget\s*=", "Contains target= attribute"),
        (r"manpreet@example\.com", "Contains placeholder email"),
        (r"ManpreetS2/ApplyReady", "Contains unverified ApplyReady link"),
        (r"Operating Standards|Engineering Principles", "Operating Standards / Engineering Principles not removed"),
        (r"03--operating-standards", "Old standards anchor remains"),
        (r"scoring_orchestrator\.py|mmaStriking\.v15\.test\.tsx|src/game/engine\.ts|fetcher\.ts", "Inline source filenames remain"),
    ]
    for pat, msg in checks:
        if re.search(pat, md, flags=re.IGNORECASE):
            errors.append(f"GFM check failed: {msg}")
    print("[gfm-static] Verified zero forbidden GFM constructs, standards text, or inline filenames")
    return errors


def check_github_markdown_api(md: str) -> list[str]:
    errors: list[str] = []
    payload = json.dumps({"text": md, "mode": "gfm", "context": "ManpreetS2/ManpreetS2"})
    proc = subprocess.run(
        ["gh", "api", "markdown", "--input", "-"],
        input=payload,
        capture_output=True,
        text=True,
        timeout=30,
    )
    if proc.returncode != 0:
        return [f"gh api markdown failed: {proc.stderr.strip()}"]
    rendered = proc.stdout
    for forbidden in ("&lt;script", "&lt;style", "&lt;svg", "&lt;picture"):
        if forbidden in rendered:
            errors.append(f"GitHub sanitized/escaped tag into literal text: {forbidden}")
    picture_count = rendered.count("<picture")
    img_count = rendered.count("<img")
    if picture_count < 5:
        errors.append(f"Expected >= 5 <picture> elements (hero, 2 dividers, tech strip, footer), got {picture_count}")
    if img_count < 12:
        errors.append(f"Expected >= 12 <img> elements (hero, 2 dividers, 7 illustrations, tech strip, footer), got {img_count}")
    for anchor in ("01--engineered-systems", "02--technical-capabilities"):
        if f'id="user-content-{anchor}"' not in rendered:
            errors.append(f"Missing anchor id=user-content-{anchor} in rendered HTML")
    for idx, slug in enumerate(
        (
            "01-careerpilot.webp",
            "02-equitytrace.webp",
            "03-react.webp",
            "04-strikecaller.webp",
            "05-system-down-simulator.webp",
            "06-pagepulse.webp",
            "07-integrationlab.webp",
        ),
        start=1,
    ):
        if f'href="./assets/illustrations/{slug}"' not in rendered:
            errors.append(f"Thumbnail #{idx} does not link to full-res ./assets/illustrations/{slug}")
    if "prefers-color-scheme: dark" not in rendered:
        errors.append("Dark mode <source> missing from rendered HTML")
    if "max-width: 500px" not in rendered:
        errors.append("Mobile <source> missing from rendered HTML")
    print(f"[gh-markdown] Rendered cleanly: {picture_count} <picture>, {img_count} <img>, anchors & dark/light/mobile preserved")
    return errors


def check_outbound_links(md: str) -> list[str]:
    errors: list[str] = []
    urls = sorted(set(re.findall(r"https://[^\s)\"<>]+", md)))
    for url in urls:
        proc = subprocess.run(
            ["curl", "-sL", "-o", "/dev/null", "-w", "%{http_code}", "--max-time", "20", url],
            capture_output=True,
            text=True,
            timeout=25,
        )
        if proc.returncode != 0:
            errors.append(f"curl error for {url}: {proc.stderr.strip()}")
            continue
        code = int(proc.stdout.strip() or "0")
        if "linkedin.com" in url and code == 999:
            print(f"[link 999 (bot-restricted)] {url}")
        elif code >= 400 or code == 0:
            errors.append(f"HTTP {code} for {url}")
        else:
            print(f"[link {code}] {url}")
    return errors


def main() -> int:
    md = README.read_text(encoding="utf-8")
    all_errors: list[str] = []
    all_errors.extend(check_local_assets(md))
    all_errors.extend(check_forbidden_gfm_constructs(md))
    all_errors.extend(check_github_markdown_api(md))
    all_errors.extend(check_outbound_links(md))
    if all_errors:
        print("\nFAILURES:")
        for e in all_errors:
            print(" -", e)
        return 1
    print("\nALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
