#!/usr/bin/env python3
"""Audit tagby-admin-front route reachability from navigation and route refs."""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable


ROOT = Path(__file__).resolve().parents[2]
DEFAULT_ADMIN_ROOT = ROOT / "tagby-admin-front"
DEFAULT_REPORTS_ROOT = ROOT / "api-knowledge-graph" / "reports"


@dataclass
class RouteInfo:
    name: str
    path: str
    component: str
    component_file: str
    router_file: str
    status: str = "url_only_candidate_dead"
    evidence: list[str] = field(default_factory=list)
    nav_present: bool = False
    static_ref_files: list[str] = field(default_factory=list)


def rel(path: Path, root: Path) -> str:
    try:
        return str(path.relative_to(root))
    except ValueError:
        return str(path)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def strip_js_comments(text: str) -> str:
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.DOTALL)
    return re.sub(r"(^|[^:])//.*", r"\1", text)


def component_to_file(component: str) -> str:
    if component.startswith("@/"):
        return "src/" + component[2:]
    return component


def iter_source_files(root: Path) -> Iterable[Path]:
    ignored_dirs = {
        ".git",
        "node_modules",
        "dist",
        "build",
        "coverage",
    }
    ignored_prefixes = (
        "src/router/",
        "src/navigation/",
        "src/views/example/",
        "src/@fake-db/",
    )
    for path in (root / "src").rglob("*"):
        if not path.is_file() or path.suffix not in {".js", ".vue", ".ts"}:
            continue
        if any(part in ignored_dirs for part in path.parts):
            continue
        relative = rel(path, root)
        if relative.startswith(ignored_prefixes):
            continue
        yield path


def parse_routes(admin_root: Path) -> dict[str, RouteInfo]:
    routes: dict[str, RouteInfo] = {}
    for path in sorted((admin_root / "src/router/tagby").glob("*.js")):
        text = strip_js_comments(read_text(path))
        for match in re.finditer(
            r"path:\s*[\"'](?P<path>[^\"']+)[\"']"
            r"[\s\S]{0,900}?name:\s*[\"'](?P<name>[^\"']+)[\"']"
            r"[\s\S]{0,1200}?component:\s*\(\)\s*=>\s*import\(\s*[\"'](?P<component>[^\"']+)[\"']\s*\)",
            text,
        ):
            component = match.group("component")
            name = match.group("name")
            routes[name] = RouteInfo(
                name=name,
                path=match.group("path"),
                component=component,
                component_file=component_to_file(component),
                router_file=rel(path, admin_root),
            )
    return routes


def parse_navigation_routes(admin_root: Path) -> set[str]:
    nav_path = admin_root / "src/navigation/vertical/tagby.js"
    if not nav_path.exists():
        return set()
    text = strip_js_comments(read_text(nav_path))
    return set(re.findall(r"route:\s*[\"']([^\"']+)[\"']", text))


def parse_static_route_refs(admin_root: Path, route_names: set[str]) -> dict[str, set[str]]:
    refs: dict[str, set[str]] = {name: set() for name in route_names}
    for path in iter_source_files(admin_root):
        text = strip_js_comments(read_text(path))
        relative = rel(path, admin_root)
        candidates: set[str] = set()
        candidates.update(re.findall(r"name:\s*[\"']([^\"']+)[\"']", text))
        candidates.update(re.findall(r"\$router\.(?:push|replace)\(\s*[\"']([^\"']+)[\"']", text))
        candidates.update(re.findall(r"\brouter\.(?:push|replace)\(\s*[\"']([^\"']+)[\"']", text))
        candidates.update(re.findall(r"\broute:\s*[\"']([^\"']+)[\"']", text))
        candidates.update(re.findall(r"[\"']([^\"']+)[\"']", text))
        for name in candidates & route_names:
            refs.setdefault(name, set()).add(relative)
    return refs


def parse_dynamic_route_refs(admin_root: Path) -> list[str]:
    dynamic_files: set[str] = set()
    dynamic_patterns = [
        r"\brouter\.(?:push|replace)\(\s*(?!\{|\s*[\"'])",
        r"\$router\.(?:push|replace)\(\s*(?!\{|\s*[\"'])",
        r":to=\s*[\"'](?!\{\s*name:)",
    ]
    for path in iter_source_files(admin_root):
        text = strip_js_comments(read_text(path))
        if any(re.search(pattern, text) for pattern in dynamic_patterns):
            dynamic_files.add(rel(path, admin_root))
    return sorted(dynamic_files)


def classify_routes(admin_root: Path) -> dict[str, object]:
    routes = parse_routes(admin_root)
    nav_routes = parse_navigation_routes(admin_root)
    route_names = set(routes)
    refs = parse_static_route_refs(admin_root, route_names)
    orphan_nav_routes = sorted(nav_routes - route_names)

    for name, route in routes.items():
        route.nav_present = name in nav_routes
        route.static_ref_files = sorted(refs.get(name, set()))
        if route.nav_present:
            route.status = "live_direct"
            route.evidence = ["navigation: src/navigation/vertical/tagby.js"]
        elif route.static_ref_files:
            route.status = "live_depth"
            route.evidence = [f"static route ref: {item}" for item in route.static_ref_files[:12]]
        else:
            route.status = "url_only_candidate_dead"
            route.evidence = ["no navigation entry or static route reference discovered"]

    counts: dict[str, int] = {}
    for route in routes.values():
        counts[route.status] = counts.get(route.status, 0) + 1

    return {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "admin_root": str(admin_root),
        "counts": counts,
        "routes": [asdict(route) for route in sorted(routes.values(), key=lambda item: (item.status, item.name))],
        "orphan_nav_routes": orphan_nav_routes,
        "dynamic_route_ref_files": parse_dynamic_route_refs(admin_root),
    }


def render_markdown(result: dict[str, object]) -> str:
    routes = result["routes"]
    assert isinstance(routes, list)
    counts = result["counts"]
    assert isinstance(counts, dict)
    lines = [
        "# Admin Front Route Reachability",
        "",
        "Generated by `tools/admin_route_audit/admin_route_audit.py`.",
        "",
        "Routes are classified from `src/navigation/vertical/tagby.js`, `src/router/tagby/*`, and static route references in admin source files.",
        "",
        "## Summary",
        "",
        "| Status | Count | Meaning |",
        "| --- | ---: | --- |",
        f"| `live_direct` | {counts.get('live_direct', 0)} | Registered in navigation and router |",
        f"| `live_depth` | {counts.get('live_depth', 0)} | Not in navigation, but statically referenced by code |",
        f"| `url_only_candidate_dead` | {counts.get('url_only_candidate_dead', 0)} | Router exists, but only direct URL entry was discovered |",
        "",
    ]
    for status, heading in [
        ("url_only_candidate_dead", "URL Only Candidate Dead"),
        ("live_direct", "Live Direct"),
        ("live_depth", "Live Depth"),
    ]:
        lines.extend(
            [
                f"## {heading}",
                "",
                "| Route | Path | Component | Evidence |",
                "| --- | --- | --- | --- |",
            ]
        )
        found = False
        for route in routes:
            if not isinstance(route, dict) or route.get("status") != status:
                continue
            found = True
            evidence = "<br>".join(f"`{item}`" for item in route.get("evidence", [])[:3])
            lines.append(
                f"| `{route['name']}` | `{route['path']}` | `{route['component_file']}` | {evidence} |"
            )
        if not found:
            lines.append("| `none` | `none` | `none` | `none` |")
        lines.append("")

    orphan_nav_routes = result["orphan_nav_routes"]
    dynamic_route_ref_files = result["dynamic_route_ref_files"]
    assert isinstance(orphan_nav_routes, list)
    assert isinstance(dynamic_route_ref_files, list)
    lines.extend(
        [
            "## Orphan Navigation",
            "",
            "Navigation route names that do not match any `src/router/tagby` route.",
            "",
        ]
    )
    lines.extend([f"- `{item}`" for item in orphan_nav_routes] or ["- none"])
    lines.extend(
        [
            "",
            "## Dynamic Route References",
            "",
            "Files with dynamic navigation that static route-name matching could not fully resolve.",
            "",
        ]
    )
    lines.extend([f"- `{item}`" for item in dynamic_route_ref_files[:80]] or ["- none"])
    lines.append("")
    return "\n".join(lines)


def write_report(result: dict[str, object], reports_root: Path) -> list[Path]:
    reports_root.mkdir(parents=True, exist_ok=True)
    json_path = reports_root / "admin-front-route-reachability.json"
    md_path = reports_root / "admin-front-route-reachability.md"
    json_path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    md_path.write_text(render_markdown(result) + "\n", encoding="utf-8")
    return [json_path, md_path]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["scan", "report"])
    parser.add_argument("--admin-root", default=str(DEFAULT_ADMIN_ROOT))
    parser.add_argument("--reports-root", default=str(DEFAULT_REPORTS_ROOT))
    args = parser.parse_args(argv)

    admin_root = Path(args.admin_root).expanduser().resolve()
    result = classify_routes(admin_root)
    if args.command == "scan":
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    written = write_report(result, Path(args.reports_root).expanduser().resolve())
    for path in written:
        print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
