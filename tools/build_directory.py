"""Schema validator and Markdown/SVG generator for awesome-local-first-ai."""
from __future__ import annotations

import argparse
import sys
import tomllib
from collections import Counter
from pathlib import Path

ALLOWED_STATUS = {"ACTIVE", "MATURE", "EXPERIMENTAL", "ARCHIVED"}
ALLOWED_LICENSES = {"MIT", "Apache-2.0", "BSD-3-Clause", "MPL-2.0", "GPL-3.0"}
ALLOWED_RAM = {"<100MB", "<1GB-RAM", "<4GB-RAM", "<8GB-RAM"}
STATUS_BADGE = {
    "ACTIVE": "`active`",
    "MATURE": "`mature`",
    "EXPERIMENTAL": "`experimental`",
    "ARCHIVED": "`archived`",
}


def load_and_validate(registry_path: Path) -> dict:
    data = tomllib.loads(registry_path.read_text(encoding="utf-8"))
    projects = data.get("projects", [])
    if len(projects) < 12:
        raise ValueError("Registry must contain at least 12 projects")

    seen_urls: set[str] = set()
    seen_names: set[str] = set()
    for idx, p in enumerate(projects):
        for req in ("name", "repo", "url", "category", "status", "license", "language", "hardware", "ram_floor", "summary"):
            if req not in p or not p[req]:
                raise ValueError(f"Entry #{idx} missing required field '{req}'")
        if p["status"] not in ALLOWED_STATUS:
            raise ValueError(f"{p['name']}: invalid status '{p['status']}'")
        if p["license"] not in ALLOWED_LICENSES:
            raise ValueError(f"{p['name']}: unapproved license '{p['license']}'")
        if p["ram_floor"] not in ALLOWED_RAM:
            raise ValueError(f"{p['name']}: invalid ram_floor '{p['ram_floor']}'")
        if p["url"] in seen_urls or p["name"].lower() in seen_names:
            raise ValueError(f"Duplicate project detected: {p['name']}")
        if len(p["summary"]) > 200:
            raise ValueError(f"{p['name']}: summary exceeds 200 chars")
        seen_urls.add(p["url"])
        seen_names.add(p["name"].lower())
    return data


def render_svg_chart(projects: list[dict]) -> str:
    cats = Counter(p["category"] for p in projects)
    rows_svg = []
    max_c = max(cats.values())
    y = 64
    palette = ["#38bdf8", "#818cf8", "#34d399", "#f472b6", "#fbbf24", "#fb923c"]

    for idx, (cat, count) in enumerate(cats.items()):
        bar_w = int((count / max_c) * 260)
        color = palette[idx % len(palette)]
        rows_svg.append(
            f'  <text x="20" y="{y}" fill="#cbd5e1" font-family="monospace" font-size="12">{cat}</text>\n'
            f'  <rect x="315" y="{y - 11}" width="{bar_w}" height="13" rx="2" fill="{color}" />\n'
            f'  <text x="{325 + bar_w}" y="{y}" fill="#f8fafc" font-family="monospace" font-size="12">{count}</text>'
        )
        y += 26

    active_n = sum(1 for p in projects if p["status"] in {"ACTIVE", "MATURE"})
    archived_n = sum(1 for p in projects if p["status"] == "ARCHIVED")
    height = y + 18
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="640" height="{height}" viewBox="0 0 640 {height}">
  <rect width="640" height="{height}" rx="8" fill="#0d1117" stroke="#30363d" stroke-width="1"/>
  <text x="20" y="30" fill="#e6edf3" font-family="monospace" font-size="13" font-weight="bold">awesome-local-first-ai ({len(projects)} projects: {active_n} active/mature, {archived_n} archived)</text>
{chr(10).join(rows_svg)}
</svg>
"""


def render_readme(data: dict) -> str:
    projects = data["projects"]
    categories: dict[str, list[dict]] = {}
    for p in projects:
        categories.setdefault(p["category"], []).append(p)

    lines = [
        "# awesome-local-first-ai",
        "",
        "A curated directory of local inference engines, embedded vector/hybrid indexes, WebGPU runtimes, CRDT sync stores, and local developer tools.",
        "",
        "Entries live in [`registry/projects.toml`](registry/projects.toml) and are checked in CI by [`tools/build_directory.py`](tools/build_directory.py) so license tags, memory floors, and active vs. archived status stay accurate.",
        "",
        "![Category breakdown](assets/ecosystem-breakdown.svg)",
        "",
        "## Contents",
        "",
    ]

    for cat in categories:
        anchor = cat.lower().replace(" ", "-").replace("&", "").replace(",", "").replace("--", "-")
        lines.append(f"- [{cat}](#{anchor}) ({len(categories[cat])})")
    lines.append("")

    for cat, items in categories.items():
        lines.append(f"## {cat}")
        lines.append("")
        lines.append("| Project | Status | Language / License | RAM & Targets | Notes |")
        lines.append("| :--- | :---: | :---: | :--- | :--- |")
        for p in items:
            hw = ", ".join(f"`{h}`" for h in p["hardware"])
            lines.append(
                f"| [{p['name']}]({p['url']}) | {STATUS_BADGE[p['status']]} | `{p['language']}` / `{p['license']}` | `{p['ram_floor']}` · {hw} | {p['summary']} |"
            )
        lines.append("")

    lines.extend(
        [
            "## Updating",
            "",
            "Edit `registry/projects.toml`, then rebuild `README.md` and `assets/ecosystem-breakdown.svg`:",
            "",
            "```bash",
            "python3 tools/build_directory.py",
            "python3 tools/build_directory.py --check",
            "python3 -m unittest discover -s tests -v",
            "```",
            "",
            "## License",
            "",
            "MIT",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    root = Path(__file__).resolve().parents[1]
    data = load_and_validate(root / "registry" / "projects.toml")
    readme_out = render_readme(data)
    svg_out = render_svg_chart(data["projects"])

    readme_path = root / "README.md"
    svg_path = root / "assets" / "ecosystem-breakdown.svg"
    svg_path.parent.mkdir(parents=True, exist_ok=True)

    if args.check:
        if not readme_path.exists() or readme_path.read_text(encoding="utf-8") != readme_out:
            print("README.md out of sync with registry/projects.toml", file=sys.stderr)
            return 1
        print(f"validated {len(data['projects'])} entries")
        return 0

    svg_path.write_text(svg_out, encoding="utf-8")
    readme_path.write_text(readme_out, encoding="utf-8")
    print(f"wrote README.md and assets/ecosystem-breakdown.svg ({len(data['projects'])} entries)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
