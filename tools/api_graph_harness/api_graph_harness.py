#!/usr/bin/env python3
"""Build an Obsidian API knowledge graph for Tagby repositories.

The harness is intentionally conservative:
- code is the source of truth for auto-discovered facts
- markdown outside AUTO blocks is preserved
- writes require an explicit --approved-by value
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable


ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CONFIG_PATH = ROOT / "api_graph_config.json"
APP_ROOT = ROOT / "tagby-app-2.0"
LEGACY_ROOT = ROOT / "tagby-api-2.0"
BACKEND_ROOT = ROOT / "tagby-backend"
DOCS_ROOT = ROOT / "api-knowledge-graph"
API_DOCS_ROOT = DOCS_ROOT / "apis"
USED_BY_APP_DOCS_ROOT = DOCS_ROOT / "used-by" / "tagby-app-2.0"
PROVIDED_BY_LEGACY_DOCS_ROOT = DOCS_ROOT / "provided-by" / "tagby-api-2.0"
PROVIDED_BY_BACKEND_DOCS_ROOT = DOCS_ROOT / "provided-by" / "tagby-backend"
REPO_DOCS_ROOT = DOCS_ROOT / "repos"
DOMAIN_DOCS_ROOT = DOCS_ROOT / "domains"
REPORTS_ROOT = DOCS_ROOT / "reports"


@dataclass(frozen=True)
class GraphConfig:
    root: Path
    docs_root: Path
    app_root: Path
    legacy_root: Path
    backend_root: Path


def resolve_config_path(value: str | None) -> Path | None:
    if value:
        return Path(value).expanduser().resolve()
    return DEFAULT_CONFIG_PATH if DEFAULT_CONFIG_PATH.exists() else None


def load_graph_config(path: Path | None) -> GraphConfig:
    if not path:
        return GraphConfig(
            root=ROOT,
            docs_root=DOCS_ROOT,
            app_root=APP_ROOT,
            legacy_root=LEGACY_ROOT,
            backend_root=BACKEND_ROOT,
        )
    data = json.loads(path.read_text(encoding="utf-8"))
    base = path.parent

    def config_path(value: str | None, default: Path) -> Path:
        if not value:
            return default
        candidate = Path(value).expanduser()
        if not candidate.is_absolute():
            candidate = base / candidate
        return candidate.resolve()

    repos = data.get("repos", {})
    return GraphConfig(
        root=config_path(data.get("workspace_root"), base),
        docs_root=config_path(data.get("docs_root"), base / "api-knowledge-graph"),
        app_root=config_path(repos.get("tagby-app-2.0"), ROOT / "tagby-app-2.0"),
        legacy_root=config_path(repos.get("tagby-api-2.0"), ROOT / "tagby-api-2.0"),
        backend_root=config_path(repos.get("tagby-backend"), ROOT / "tagby-backend"),
    )


def apply_graph_config(config: GraphConfig) -> None:
    global ROOT
    global APP_ROOT
    global LEGACY_ROOT
    global BACKEND_ROOT
    global DOCS_ROOT
    global API_DOCS_ROOT
    global USED_BY_APP_DOCS_ROOT
    global PROVIDED_BY_LEGACY_DOCS_ROOT
    global PROVIDED_BY_BACKEND_DOCS_ROOT
    global REPO_DOCS_ROOT
    global DOMAIN_DOCS_ROOT
    global REPORTS_ROOT

    ROOT = config.root
    APP_ROOT = config.app_root
    LEGACY_ROOT = config.legacy_root
    BACKEND_ROOT = config.backend_root
    DOCS_ROOT = config.docs_root
    API_DOCS_ROOT = DOCS_ROOT / "apis"
    USED_BY_APP_DOCS_ROOT = DOCS_ROOT / "used-by" / "tagby-app-2.0"
    PROVIDED_BY_LEGACY_DOCS_ROOT = DOCS_ROOT / "provided-by" / "tagby-api-2.0"
    PROVIDED_BY_BACKEND_DOCS_ROOT = DOCS_ROOT / "provided-by" / "tagby-backend"
    REPO_DOCS_ROOT = DOCS_ROOT / "repos"
    DOMAIN_DOCS_ROOT = DOCS_ROOT / "domains"
    REPORTS_ROOT = DOCS_ROOT / "reports"

TARGET_PATHS = {
    "/campaign/mission/detail/inf",
    "/campaign/mission/list/inf",
    "/posting-confirm/v2/inf/manage/",
    "/pre-posting/submit/",
    "/campaign-guide/list/inf/",
}

API_DISPLAY_NAMES = {
    ("GET", "/campaign/mission/detail/inf"): "Mission Detail",
    ("GET", "/campaign/mission/list/inf"): "Mission List",
    ("GET", "/posting-confirm/v2/inf/manage"): "Posting Manage",
    ("POST", "/pre-posting/submit"): "Pre Posting Submit",
    ("GET", "/campaign-guide/list/inf"): "Campaign Guide List",
}

USED_BY_DISPLAY_NAMES = {
    ("campaignMissionDetailInf", "getCampaignPostingManagement"): "Mission Detail Usage",
    ("asyncJoinedCampaigns", "getJoinedCampaigns"): "Joined Campaigns",
    ("campaignPostingManagement", "getCampaignPostingManagement"): "Posting Manage Usage",
    ("campaignPostingManagement", "getExpgCampaignPostingManagement"): "Expg Posting Manage Usage",
    ("campaignPrePostingYoutube", "postAddPrePostingYoutube"): "Pre Posting Youtube Submit",
    ("campaignMissionGuide", "getMissionGuide"): "Mission Guide Usage",
}

PROVIDER_DISPLAY_NAMES = {
    "get_mission_detail_for_inf": "Mission Detail Handler",
    "get_mission_list_for_inf": "Mission List Handler",
    "CampaignGuideInfoViewSet.get_inf_guide_list": "Campaign Guide Provider",
    "PostingURLInfoViewSetV2.get_compt_campaign_inf_mission_info": "Posting Manage Provider",
    "PrePostingInfoViewSet.new_create_pre_posting": "Pre Posting Submit Provider",
}

PROVIDER_PATH_ALIASES = {
    "/async/chat-room/inf/list": ["/chat-room/list/inf"],
    "/async/chat-room/{}/messages/inf": ["/chat-room/message/list/inf"],
    "/product_list": ["/commerce/product/list/inf", "/product/list/inf"],
    "/sns/tiktok-auth": ["/sns/tiktok"],
}

GENERIC_REPOSITORY_METHODS = {
    "request",
    "get",
    "post",
    "put",
    "patch",
    "delete",
}


@dataclass
class RouteAudit:
    file: str | None = None
    actual_names: set[str] = field(default_factory=set)
    hidden_names: set[str] = field(default_factory=set)
    hold_names: set[str] = field(default_factory=set)


@dataclass
class AppUsage:
    path_const: str
    path: str
    http_method: str | None = None
    api_file: str | None = None
    api_class: str | None = None
    api_method: str | None = None
    repository_methods: list[str] = field(default_factory=list)
    repository_callers: list[str] = field(default_factory=list)
    business_callers: list[str] = field(default_factory=list)
    screen_candidates: list[str] = field(default_factory=list)
    screen_audit_file: str | None = None
    usage_status: str = "unknown"
    confidence: str = "unverified"


@dataclass
class Provider:
    system: str
    path: str
    http_methods: list[str]
    file: str
    symbol: str
    confidence: str


@dataclass
class MigrationLink:
    status: str
    counterpart_key: str
    counterpart_path: str
    direction: str
    evidence: str
    confidence: str


@dataclass
class ApiNode:
    path: str
    http_method: str
    app_usages: list[AppUsage] = field(default_factory=list)
    legacy_providers: list[Provider] = field(default_factory=list)
    backend_providers: list[Provider] = field(default_factory=list)
    migration_links: list[MigrationLink] = field(default_factory=list)
    provider_status: str = "unknown"
    migration_status: str = "not-started"
    usage_status: str = "unknown"
    confidence: str = "unverified"

    @property
    def key(self) -> str:
        return f"{self.http_method} {self.path}"


@dataclass(frozen=True)
class RelatedApi:
    relation: str
    node: ApiNode
    why: str


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def iter_files(root: Path, suffix: str) -> Iterable[Path]:
    if not root.exists():
        return []
    ignored = {".git", ".dart_tool", "build", "node_modules", "venv", ".venv", "__pycache__"}
    for path in root.rglob(f"*{suffix}"):
        if any(part in ignored for part in path.parts):
            continue
        yield path


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def normalize_path(path: str) -> str:
    path = path.strip().strip('"').strip("'")
    if not path.startswith("/"):
        path = "/" + path
    path = re.sub(r"//+", "/", path)
    return path


def normalize_no_slash(path: str) -> str:
    return normalize_path(path).rstrip("/")


def normalize_match_key(path: str) -> str:
    path = normalize_no_slash(path)
    path = re.sub(r"<(?:[^:>/]+:)?[^>/]+>", "{}", path)
    path = re.sub(r"\{[^}/]+\}", "{}", path)
    path = re.sub(r":[A-Za-z_][A-Za-z0-9_]*", "{}", path)
    return path.lower()


def slugify(method: str, path: str) -> str:
    raw = f"{method}-{path.strip('/') or 'root'}"
    raw = raw.replace("{", "").replace("}", "")
    raw = re.sub(r"[^A-Za-z0-9]+", "-", raw).strip("-")
    return raw or "api"


def slugify_text(text: str) -> str:
    raw = re.sub(r"[^A-Za-z0-9]+", "-", text).strip("-")
    return raw or "node"


def filename_safe(text: str) -> str:
    text = re.sub(r"[/:\\]+", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text or "Node"


def humanize_identifier(text: str) -> str:
    text = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", text)
    text = text.replace("_", " ").replace("-", " ").replace(".", " ")
    text = re.sub(r"\s+", " ", text).strip()
    return text.title() if text else "Node"


def api_display_name(node: ApiNode) -> str:
    key = (node.http_method, normalize_no_slash(node.path))
    return API_DISPLAY_NAMES.get(key, humanize_identifier(node.path.strip("/").replace("/", " ")))


def used_by_display_name(usage: AppUsage) -> str:
    key = (usage.path_const, usage.api_method or "")
    return USED_BY_DISPLAY_NAMES.get(key, humanize_identifier(usage.api_method or usage.path_const))


def provider_display_name(provider: Provider) -> str:
    return PROVIDER_DISPLAY_NAMES.get(provider.symbol, humanize_identifier(provider.symbol))


def api_endpoint_label(node: ApiNode) -> str:
    return f"{node.http_method} {node.path}"


def wiki_link(path: Path, label: str, vault_root: Path = DOCS_ROOT) -> str:
    try:
        target = path.relative_to(vault_root).with_suffix("")
    except ValueError:
        target = path.with_suffix("")
    return f"[[{target}|{label}]]"


def scan_app(root: Path | None = None) -> dict[str, list[AppUsage]]:
    root = root or APP_ROOT
    constants: dict[str, str] = {}
    for path in iter_files(root / "lib", ".dart"):
        if "constant" not in str(path):
            continue
        text = read_text(path)
        for name, value in re.findall(r"(?:static\s+)?const\s+String\s+(\w+)\s*=\s*\"([^\"]+)\"", text):
            constants[name] = normalize_path(value)

    usages_by_path: dict[str, list[AppUsage]] = {}
    dart_files = list(iter_files(root / "lib", ".dart"))
    route_audit = load_route_audit(root)
    for path in dart_files:
        if path.name.endswith(".g.dart"):
            continue
        text = strip_dart_comments(read_text(path))
        for api_class, http_method, const_name, method_name in parse_retrofit_declarations(text):
            api_path = constants.get(const_name)
            if not api_path:
                continue
            usage = AppUsage(
                path_const=const_name,
                path=api_path,
                http_method=http_method,
                api_file=rel(path),
                api_class=api_class,
                api_method=method_name,
            )
            usage.repository_methods, usage.repository_callers = find_repository_wrappers(dart_files, usage, root)
            usage.business_callers = find_callers_for_symbols(dart_files, usage.repository_methods, root, category="business")
            usage.screen_candidates = find_screen_candidates(
                dart_files,
                usage.repository_methods,
                root,
                route_audit,
            )
            usage.screen_audit_file = route_audit.file
            usage.usage_status = classify_app_usage(usage)
            usage.confidence = "confirmed" if usage.repository_callers or usage.business_callers else "weak"
            usages_by_path.setdefault(api_path, []).append(usage)

    declared_paths = {v: k for k, v in constants.items()}
    for api_path in TARGET_PATHS:
        if api_path not in usages_by_path and normalize_no_slash(api_path) not in {
            normalize_no_slash(p) for p in usages_by_path
        }:
            const_name = declared_paths.get(api_path)
            if const_name:
                usages_by_path.setdefault(api_path, []).append(
                    AppUsage(
                        path_const=const_name,
                        path=api_path,
                        usage_status="declared-only",
                        confidence="weak",
                    )
                )
    return usages_by_path


def strip_dart_comments(text: str) -> str:
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.DOTALL)
    return re.sub(r"//.*", "", text)


def load_route_audit(root: Path) -> RouteAudit:
    audit_files = sorted((root / "docs").glob("route-exposure-audit-*.md"))
    if not audit_files:
        return RouteAudit()
    audit_path = audit_files[-1]
    audit = RouteAudit(file=rel(audit_path))
    mode = "actual"
    for line in read_text(audit_path).splitlines():
        if line.startswith("## 실제 화면 기준 미노출"):
            mode = "hidden"
        elif line.startswith("## 이름은 legacy지만 실제 사용"):
            mode = "actual"
        elif line.startswith("## 동적 URL"):
            mode = "hold"
        elif line.startswith("## 정리 우선순위"):
            mode = "hidden"

        names = extract_screen_like_names(line)
        if not names:
            continue
        if "실제 사용" in line or mode == "actual":
            audit.actual_names.update(names)
        elif "보류" in line or mode == "hold":
            audit.hold_names.update(names)
        elif "미노출" in line or "레거시 후보" in line or mode == "hidden":
            audit.hidden_names.update(names)
    audit.actual_names.difference_update(audit.hidden_names)
    return audit


def extract_screen_like_names(text: str) -> set[str]:
    return set(
        re.findall(
            r"`([A-Z][A-Za-z0-9]*(?:Route|Screen|Modal|Sheet|BottomSheet|Browser|Page|Widget))`",
            text,
        )
    )


def screen_like_classes(text: str) -> list[str]:
    return re.findall(
        r"\bclass\s+([A-Z][A-Za-z0-9]*(?:Screen|Modal|Sheet|BottomSheet|Browser|Page|Widget))\b",
        text,
    )


def parse_retrofit_declarations(text: str) -> list[tuple[str, str, str, str]]:
    declarations: list[tuple[str, str, str, str]] = []
    class_matches = list(re.finditer(r"abstract\s+class\s+(\w+)", text))
    for index, class_match in enumerate(class_matches):
        class_name = class_match.group(1)
        body_start = class_match.end()
        body_end = class_matches[index + 1].start() if index + 1 < len(class_matches) else len(text)
        body = text[body_start:body_end]
        for match in re.finditer(
            r"@(GET|POST|PUT|PATCH|DELETE)\(\s*ApiPaths\.(\w+)\s*\)[\s\S]{0,900}?"
            r"Future<[^>]+>\s+(\w+)\s*\(",
            body,
            flags=re.MULTILINE,
        ):
            http_method, const_name, method_name = match.groups()
            declarations.append((class_name, http_method, const_name, method_name))
    return declarations


def find_repository_wrappers(dart_files: list[Path], usage: AppUsage, root: Path) -> tuple[list[str], list[str]]:
    if not usage.api_class or not usage.api_method:
        return [], []
    methods: list[str] = []
    callers: list[str] = []
    for path in dart_files:
        if "/data/repository/" not in str(path):
            continue
        text = strip_dart_comments(read_text(path))
        field_names = api_field_names(text, usage.api_class)
        if not field_names:
            continue
        for field_name in field_names:
            pattern = rf"\b{re.escape(field_name)}\s*\.\s*{re.escape(usage.api_method)}\b"
            for match in re.finditer(pattern, text):
                method_name = enclosing_method_name(text, match.start())
                if method_name:
                    methods.append(method_name)
                    callers.append(f"{rel(path)}#{method_name}")
                else:
                    callers.append(rel(path))
    return sorted(set(methods)), sorted(set(callers))


def api_field_names(text: str, api_class: str) -> list[str]:
    names: list[str] = []
    patterns = [
        rf"\bfinal\s+{re.escape(api_class)}\s+(\w+)\s*;",
        rf"\blate\s+final\s+{re.escape(api_class)}\s+(\w+)\s*;",
        rf"\b{re.escape(api_class)}\s+(\w+)\s*;",
    ]
    for pattern in patterns:
        names.extend(re.findall(pattern, text))
    return sorted(set(names))


def enclosing_method_name(text: str, offset: int) -> str | None:
    for line in reversed(text[:offset].splitlines()):
        line = line.split("=>", 1)[0]
        match = re.match(r"\s*(?:[A-Za-z_]\w*(?:<[^;\n]+>)?)\s+(\w+)\s*\(", line)
        if match:
            return match.group(1)
    return None


def find_callers_for_symbols(dart_files: list[Path], symbols: list[str], root: Path, category: str) -> list[str]:
    if not symbols:
        return []
    results: list[str] = []
    for path in dart_files:
        path_text = str(path)
        if category == "repository" and "/data/repository/" not in path_text:
            continue
        if category == "business" and "/features/" not in path_text:
            continue
        text = strip_dart_comments(read_text(path))
        if any(re.search(rf"\b{re.escape(symbol)}\b", text) for symbol in symbols):
            results.append(rel(path))
    return sorted(set(results))


def find_screen_candidates(
    dart_files: list[Path],
    symbols: list[str],
    root: Path,
    route_audit: RouteAudit | None = None,
) -> list[str]:
    if not symbols:
        return []
    route_audit = route_audit or RouteAudit()
    results: set[str] = set()
    symbol_files: list[Path] = []
    for path in dart_files:
        if "/features/" not in str(path):
            continue
        text = strip_dart_comments(read_text(path))
        if not any(re.search(rf"\b{re.escape(symbol)}\b", text) for symbol in symbols):
            continue
        symbol_files.append(path)
        for class_name in screen_like_classes(text):
            if is_route_audit_actual(class_name, route_audit):
                results.add(screen_candidate_label(path, class_name, route_audit))

    for caller_path in symbol_files:
        for screen_path in companion_screen_files(caller_path, dart_files):
            text = strip_dart_comments(read_text(screen_path))
            for class_name in screen_like_classes(text):
                if is_route_audit_actual(class_name, route_audit):
                    results.add(screen_candidate_label(screen_path, class_name, route_audit))

    return sorted(results)


def is_route_audit_actual(class_name: str, route_audit: RouteAudit) -> bool:
    if not route_audit.file:
        return True
    if class_name in route_audit.hidden_names:
        return False
    if class_name in route_audit.actual_names:
        return True
    route_name = class_name.replace("Screen", "Route")
    return route_name in route_audit.actual_names and route_name not in route_audit.hidden_names


def screen_candidate_label(path: Path, class_name: str, route_audit: RouteAudit) -> str:
    suffix = "route-audit: actual" if route_audit.file else "static"
    return f"{rel(path)}#{class_name} [{suffix}]"


def companion_screen_files(caller_path: Path, dart_files: list[Path]) -> list[Path]:
    if "/features/" not in str(caller_path):
        return []
    if not caller_path.name.endswith(("_bloc.dart", "_cubit.dart")):
        return []
    caller_text = strip_dart_comments(read_text(caller_path))
    controller_classes = re.findall(r"\bclass\s+([A-Z][A-Za-z0-9]*(?:Bloc|Cubit))\b", caller_text)
    if not controller_classes:
        return []
    candidates: list[Path] = []
    for path in dart_files:
        if path == caller_path or path.parent != caller_path.parent:
            continue
        if not path.name.endswith(".dart"):
            continue
        if re.search(r"(screen|modal|sheet|bottom_sheet|browser|page|widget)", path.name, flags=re.IGNORECASE):
            text = strip_dart_comments(read_text(path))
            if any(re.search(rf"\b{re.escape(class_name)}\b", text) for class_name in controller_classes):
                candidates.append(path)
    return candidates


def classify_app_usage(usage: AppUsage) -> str:
    if usage.screen_candidates:
        return "used"
    if usage.business_callers or usage.repository_callers:
        return "used"
    if usage.api_method:
        return "declared-only"
    return "unknown"


def scan_backend(root: Path | None = None) -> dict[str, list[Provider]]:
    root = root or BACKEND_ROOT
    providers: dict[str, list[Provider]] = {}
    endpoint_root = root / "application/api/src/endpoint"
    inherited_prefixes = backend_inherited_router_prefixes(endpoint_root)
    for path in iter_files(endpoint_root, ".py"):
        text = read_text(path)
        router_prefixes = backend_router_prefixes(text)
        domain_prefix = infer_fastapi_domain_prefix(path)
        for match in re.finditer(
            r"@(\w+)\.(get|post|put|patch|delete)\(\s*[\"']([^\"']*)[\"'][\s\S]{0,1600}?"
            r"\n\s*(?:async\s+)?def\s+(\w+)\s*\(",
            text,
            flags=re.IGNORECASE | re.MULTILINE,
        ):
            router_name, method, route_path, handler = match.groups()
            router_prefix = router_prefixes.get(router_name, "")
            base_prefixes = inherited_prefixes.get((path, router_name)) or [""]
            for base_prefix in base_prefixes:
                full_path = normalize_path(f"{base_prefix}/{router_prefix}/{route_path}")
                provider = Provider(
                    system="tagby-backend",
                    path=full_path,
                    http_methods=[method.upper()],
                    file=rel(path),
                    symbol=handler,
                    confidence="confirmed",
                )
                providers.setdefault(full_path, []).append(provider)
    return providers


def infer_fastapi_domain_prefix(path: Path) -> str:
    parts = path.parts
    if "endpoint" not in parts:
        return ""
    domain_index = parts.index("endpoint") + 1
    if domain_index >= len(parts):
        return ""
    if path.name == "__init__.py":
        return ""
    domain = parts[domain_index]
    if domain == "__init__.py" or domain.endswith(".py"):
        return ""
    return f"/{domain}"


def backend_router_prefixes(text: str) -> dict[str, str]:
    prefixes: dict[str, str] = {}
    for match in re.finditer(r"(\w+)\s*=\s*(?:API|Tagby)Router\((?P<args>.*?)\)", text, re.DOTALL):
        args = match.group("args")
        prefix_match = re.search(r"prefix\s*=\s*[\"']([^\"']*)[\"']", args)
        prefixes[match.group(1)] = prefix_match.group(1) if prefix_match else ""
    return prefixes


def backend_import_aliases(path: Path, text: str) -> dict[str, tuple[Path, str]]:
    aliases: dict[str, tuple[Path, str]] = {}
    endpoint_root = backend_endpoint_root_for_path(path)
    for imports in re.findall(r"from\s+\.\s+import\s+([^\n]+)", text):
        for raw_part in imports.split(","):
            part = raw_part.strip()
            if not part:
                continue
            match = re.match(r"(\w+)(?:\s+as\s+(\w+))?$", part)
            if not match:
                continue
            module_name, local_name = match.group(1), match.group(2) or match.group(1)
            aliases[local_name] = (path.parent / f"{module_name}.py", "router")
    if endpoint_root:
        for module_prefix, imports in re.findall(r"from\s+src\.endpoint(?:\.(\w+(?:\.\w+)*))?\s+import\s+([^\n]+)", text):
            module_base = endpoint_root
            if module_prefix:
                module_base = module_base.joinpath(*module_prefix.split("."))
            for raw_part in imports.split(","):
                part = raw_part.strip()
                if not part:
                    continue
                match = re.match(r"(\w+)(?:\s+as\s+(\w+))?$", part)
                if not match:
                    continue
                module_name, local_name = match.group(1), match.group(2) or match.group(1)
                aliases[local_name] = (module_base / f"{module_name}.py", "router")
    for module_name, imports in re.findall(r"from\s+\.(\w+)\s+import\s+([^\n]+)", text):
        module_path = path.parent / f"{module_name}.py"
        if not module_path.exists():
            module_path = path.parent / module_name / "__init__.py"
        for raw_part in imports.split(","):
            part = raw_part.strip()
            if not part:
                continue
            match = re.match(r"(\w+)(?:\s+as\s+(\w+))?$", part)
            if not match:
                continue
            imported_name, local_name = match.group(1), match.group(2) or match.group(1)
            aliases[local_name] = (module_path, imported_name)
    return aliases


def backend_endpoint_root_for_path(path: Path) -> Path | None:
    parts = path.parts
    if "endpoint" not in parts:
        return None
    return Path(*parts[: parts.index("endpoint") + 1])


def backend_inherited_router_prefixes(endpoint_root: Path) -> dict[tuple[Path, str], list[str]]:
    files = list(iter_files(endpoint_root, ".py"))
    router_prefixes_by_file: dict[Path, dict[str, str]] = {}
    aliases_by_file: dict[Path, dict[str, tuple[Path, str]]] = {}
    includes: list[tuple[Path, str, Path, str]] = []

    for path in files:
        text = read_text(path)
        router_prefixes_by_file[path] = backend_router_prefixes(text)
        aliases = backend_import_aliases(path, text)
        aliases_by_file[path] = aliases
        for included_name in re.findall(r"\b\w+\.include_router\(\s*([\w.]+)", text):
            resolved = backend_resolve_included_router(included_name, aliases)
            if not resolved:
                continue
            child_path, child_router_name = resolved
            parent_router_name = backend_include_parent_router(text, included_name)
            includes.append((path, parent_router_name, child_path, child_router_name))

    inherited: dict[tuple[Path, str], set[str]] = {}
    for parent_path, parent_router_name, child_path, child_router_name in includes:
        parent_prefix = router_prefixes_by_file.get(parent_path, {}).get(parent_router_name, "")
        inherited.setdefault((child_path, child_router_name), set()).add(normalize_path(parent_prefix))

    changed = True
    while changed:
        changed = False
        for parent_path, parent_router_name, child_path, child_router_name in includes:
            parent_own_prefix = router_prefixes_by_file.get(parent_path, {}).get(parent_router_name, "")
            parent_bases = inherited.get((parent_path, parent_router_name), {""})
            for parent_base in parent_bases:
                prefix = normalize_path(f"{parent_base}/{parent_own_prefix}")
                target = inherited.setdefault((child_path, child_router_name), set())
                if prefix not in target:
                    target.add(prefix)
                    changed = True

    return {key: sorted(value) for key, value in inherited.items()}


def backend_include_parent_router(text: str, included_name: str) -> str:
    pattern = rf"\b(\w+)\.include_router\(\s*{re.escape(included_name)}\b"
    match = re.search(pattern, text)
    return match.group(1) if match else "router"


def backend_resolve_included_router(
    included_name: str,
    aliases: dict[str, tuple[Path, str]],
) -> tuple[Path, str] | None:
    if included_name in aliases:
        return aliases[included_name]
    if "." not in included_name:
        return None
    module_name, router_name = included_name.split(".", 1)
    module = aliases.get(module_name)
    if not module:
        return None
    return module[0], router_name


def scan_legacy(root: Path | None = None) -> dict[str, list[Provider]]:
    root = root or LEGACY_ROOT
    providers: dict[str, list[Provider]] = {}
    urls_path = root / "tagby_api/config/urls.py"
    if not urls_path.exists():
        return providers
    urls_text = read_text(urls_path)
    for provider in find_django_path_providers(urls_text, urls_path):
        providers.setdefault(provider.path, []).append(provider)

    class_to_base: dict[str, str] = {}
    for base, cls in re.findall(r"router\.register\(\s*r?[\"']([^\"']*)[\"']\s*,\s*views\.(\w+)", urls_text):
        class_to_base[cls] = normalize_path(base)

    for path in iter_files(root / "tagby_api/views", ".py"):
        text = read_text(path)
        for class_match in re.finditer(r"class\s+(\w+)\([^)]*\):", text):
            class_name = class_match.group(1)
            base = class_to_base.get(class_name)
            if not base:
                continue
            class_body_start = class_match.end()
            next_class = re.search(r"\nclass\s+\w+\(", text[class_body_start:])
            class_body = text[class_body_start : class_body_start + next_class.start()] if next_class else text[class_body_start:]
            for route in find_drf_default_routes(class_body):
                full_path = normalize_path(f"{base}/{route['url_path']}")
                provider = Provider(
                    system="tagby-api-2.0",
                    path=full_path,
                    http_methods=route["methods"],
                    file=rel(path),
                    symbol=f"{class_name}.{route['method_name']}",
                    confidence="confirmed",
                )
                providers.setdefault(full_path, []).append(provider)
            for action in find_drf_actions(class_body):
                detail_prefix = "{pk}" if action["detail"] else ""
                full_path = normalize_path(f"{base}/{detail_prefix}/{action['url_path']}")
                provider = Provider(
                    system="tagby-api-2.0",
                    path=full_path,
                    http_methods=action["methods"],
                    file=rel(path),
                    symbol=f"{class_name}.{action['method_name']}",
                    confidence="confirmed",
                )
                providers.setdefault(full_path, []).append(provider)
    return providers


def find_django_path_providers(urls_text: str, urls_path: Path) -> list[Provider]:
    providers: list[Provider] = []
    pattern = re.compile(
        r"path\(\s*r?[\"']([^\"']+)[\"']\s*,\s*views\.([A-Za-z_][\w.]*)",
        re.DOTALL,
    )
    for route_path, symbol in pattern.findall(urls_text):
        if symbol in {"include"}:
            continue
        providers.append(
            Provider(
                system="tagby-api-2.0",
                path=normalize_path(route_path),
                http_methods=["ANY"],
                file=rel(urls_path),
                symbol=symbol,
                confidence="confirmed",
            )
        )
    return providers


def find_drf_default_routes(class_body: str) -> list[dict[str, object]]:
    routes: list[dict[str, object]] = []
    defaults = [
        ("create", "", ["POST"]),
        ("list", "", ["GET"]),
        ("retrieve", "{pk}", ["GET"]),
        ("update", "{pk}", ["PUT"]),
        ("partial_update", "{pk}", ["PATCH"]),
        ("destroy", "{pk}", ["DELETE"]),
    ]
    for method_name, url_path, methods in defaults:
        if re.search(rf"\n\s*def\s+{method_name}\s*\(", class_body):
            routes.append({"url_path": url_path, "methods": methods, "method_name": method_name})
    return routes


def find_drf_actions(class_body: str) -> list[dict[str, object]]:
    actions: list[dict[str, object]] = []
    pattern = re.compile(
        r"@action\((?P<args>.*?)\)(?:\s*\n\s*@[^\n]+)*\s*\n\s*def\s+(?P<name>\w+)\s*\(",
        re.DOTALL,
    )
    for match in pattern.finditer(class_body):
        args = match.group("args")
        url_match = re.search(r"url_path\s*=\s*[\"']([^\"']+)[\"']", args)
        if not url_match:
            continue
        methods_match = re.search(r"methods\s*=\s*\[([^\]]+)\]", args, re.DOTALL)
        methods = ["GET"]
        if methods_match:
            methods = [m.upper() for m in re.findall(r"[\"']([A-Za-z]+)[\"']", methods_match.group(1))]
        detail_match = re.search(r"detail\s*=\s*(True|False)", args)
        detail = bool(detail_match and detail_match.group(1) == "True")
        actions.append(
            {
                "url_path": url_match.group(1),
                "methods": methods,
                "method_name": match.group("name"),
                "detail": detail,
            }
        )
    return actions


def matching_providers(path: str, providers: dict[str, list[Provider]], method: str | None = None) -> list[Provider]:
    wanted_keys = [normalize_match_key(path)]
    wanted_keys.extend(PROVIDER_PATH_ALIASES.get(wanted_keys[0], []))
    wanted_keys = [normalize_match_key(key) for key in wanted_keys]
    wanted_method = method.upper() if method else None
    exact: list[Provider] = []
    for provider_path, provider_list in providers.items():
        if normalize_match_key(provider_path) in wanted_keys:
            exact.extend(
                provider
                for provider in provider_list
                if wanted_method is None or "ANY" in provider.http_methods or wanted_method in provider.http_methods
            )
    return exact


def build_graph(scope: str = "target") -> list[ApiNode]:
    app_usages = scan_app()
    legacy = scan_legacy()
    backend = scan_backend()
    paths = canonical_paths(set(TARGET_PATHS) | set(app_usages) | set(legacy) | set(backend))
    if scope == "target":
        target_keys = {normalize_no_slash(path) for path in TARGET_PATHS}
        paths = [path for path in paths if normalize_no_slash(path) in target_keys]
    nodes: list[ApiNode] = []
    for path in sorted(paths):
        app_for_path = matching_app_usages(path, app_usages)
        app_method = next((usage.http_method for usage in app_for_path if usage.http_method), None)
        legacy_for_path = matching_providers(path, legacy, app_method)
        backend_for_path = matching_providers(path, backend, app_method)
        method = infer_primary_method(path, app_for_path, legacy_for_path, backend_for_path)
        node = ApiNode(
            path=path,
            http_method=method,
            app_usages=app_for_path,
            legacy_providers=legacy_for_path,
            backend_providers=backend_for_path,
        )
        node.provider_status = classify_provider_status(node)
        node.migration_status = classify_migration_status(node)
        node.usage_status = classify_node_usage(node)
        node.confidence = classify_node_confidence(node)
        nodes.append(node)
    attach_migration_links(nodes)
    return filter_nodes_by_scope(nodes, scope)


def filter_nodes_by_scope(nodes: list[ApiNode], scope: str) -> list[ApiNode]:
    if scope in {"all", "target"}:
        return nodes
    if scope == "active":
        return [
            node
            for node in nodes
            if node.app_usages or node.usage_status in {"used", "declared-only"}
        ]
    if scope == "review":
        return [
            node
            for node in nodes
            if node.provider_status == "app-only"
            or (node.provider_status == "legacy-only" and node.usage_status == "used")
            or node.usage_status == "declared-only"
            or any(link.status == "migrated-via-app-wrapper" for link in node.migration_links)
        ]
    if scope == "inventory":
        return [
            node
            for node in nodes
            if node.backend_providers or node.legacy_providers
        ]
    return nodes


def attach_migration_links(nodes: list[ApiNode]) -> None:
    backend_nodes = [node for node in nodes if node.backend_providers]
    legacy_nodes = [node for node in nodes if node.legacy_providers]
    for node in nodes:
        node.migration_links = []
        if node.legacy_providers and node.backend_providers:
            node.migration_links.append(
                MigrationLink(
                    status="exact-path-mapped",
                    counterpart_key=node.key,
                    counterpart_path=node.path,
                    direction="legacy-and-backend",
                    evidence="Legacy and backend providers expose the same normalized API path.",
                    confidence="confirmed",
                )
            )

    for legacy_node in legacy_nodes:
        if legacy_node.backend_providers:
            continue
        for backend_node in backend_nodes:
            evidence = app_wrapper_replacement_evidence(legacy_node, backend_node)
            if not evidence:
                continue
            legacy_node.migration_links.append(
                MigrationLink(
                    status="migrated-via-app-wrapper",
                    counterpart_key=backend_node.key,
                    counterpart_path=backend_node.path,
                    direction="legacy-to-backend",
                    evidence=evidence,
                    confidence="confirmed",
                )
            )
            backend_node.migration_links.append(
                MigrationLink(
                    status="migrated-via-app-wrapper",
                    counterpart_key=legacy_node.key,
                    counterpart_path=legacy_node.path,
                    direction="backend-from-legacy",
                    evidence=evidence,
                    confidence="confirmed",
                )
            )

    for node in nodes:
        if node.legacy_providers and not node.backend_providers and not node.migration_links:
            node.migration_links.append(
                MigrationLink(
                    status="backend-missing",
                    counterpart_key="not discovered",
                    counterpart_path="not discovered",
                    direction="legacy-to-backend",
                    evidence="No exact backend path and no app wrapper replacement was discovered by static scan.",
                    confidence="weak",
                )
            )
        elif node.backend_providers and not node.legacy_providers and not node.migration_links:
            node.migration_links.append(
                MigrationLink(
                    status="legacy-not-found",
                    counterpart_key="not discovered",
                    counterpart_path="not discovered",
                    direction="backend-from-legacy",
                    evidence="No exact legacy path and no legacy app declaration mapping was discovered by static scan.",
                    confidence="weak",
                )
            )


def app_wrapper_replacement_evidence(legacy_node: ApiNode, backend_node: ApiNode) -> str | None:
    legacy_methods = {usage.api_method for usage in legacy_node.app_usages if usage.api_method}
    backend_repository_methods = {
        method
        for usage in backend_node.app_usages
        for method in usage.repository_methods
    }
    overlap = sorted(legacy_methods & backend_repository_methods)
    if not overlap:
        return None
    return (
        "Legacy app Retrofit method(s) "
        f"{', '.join(overlap)} are no longer called directly; "
        f"the same app repository wrapper method(s) call {backend_node.key}."
    )


def canonical_paths(paths: Iterable[str]) -> list[str]:
    canonical: dict[str, str] = {}
    for path in paths:
        key = normalize_match_key(path)
        current = canonical.get(key)
        if current is None:
            canonical[key] = normalize_path(path)
        elif current.endswith("/") and not path.endswith("/"):
            canonical[key] = normalize_path(path)
    return list(canonical.values())


def matching_app_usages(path: str, usages: dict[str, list[AppUsage]]) -> list[AppUsage]:
    wanted = normalize_match_key(path)
    result: list[AppUsage] = []
    for usage_path, usage_list in usages.items():
        if normalize_match_key(usage_path) == wanted:
            result.extend(usage_list)
    return result


def infer_primary_method(path: str, app: list[AppUsage], legacy: list[Provider], backend: list[Provider]) -> str:
    for usage in app:
        if usage.http_method:
            return usage.http_method
    for provider in backend + legacy:
        if provider.http_methods:
            return provider.http_methods[0]
    return "ANY"


def classify_provider_status(node: ApiNode) -> str:
    has_app = bool(node.app_usages)
    has_legacy = bool(node.legacy_providers)
    has_backend = bool(node.backend_providers)
    if has_legacy and has_backend:
        return "both"
    if has_legacy:
        return "legacy-only"
    if has_backend:
        return "backend-only"
    if has_app:
        return "app-only"
    return "unknown"


def classify_migration_status(node: ApiNode) -> str:
    if node.provider_status == "both":
        return "mapped"
    if node.provider_status == "backend-only":
        return "migrated"
    if node.provider_status == "legacy-only":
        return "not-started"
    if node.provider_status == "app-only":
        return "missing-provider"
    return "not-started"


def classify_node_usage(node: ApiNode) -> str:
    statuses = {usage.usage_status for usage in node.app_usages}
    if "used" in statuses:
        return "used"
    if "declared-only" in statuses:
        return "declared-only"
    if node.backend_providers or node.legacy_providers:
        return "provider-only"
    return "unknown"


def classify_node_confidence(node: ApiNode) -> str:
    if node.app_usages and (node.backend_providers or node.legacy_providers):
        return "confirmed"
    if node.app_usages or node.backend_providers or node.legacy_providers:
        return "likely"
    return "unverified"


def api_current_state(node: ApiNode) -> str:
    if node.usage_status == "declared-only":
        return "declared-but-unused"
    if node.usage_status == "used" and node.provider_status == "backend-only":
        return "active-backend"
    if node.usage_status == "used" and node.provider_status == "legacy-only":
        return "active-legacy"
    if node.usage_status == "used" and node.provider_status == "both":
        return "active-mixed"
    if node.usage_status == "provider-only":
        return "provider-only"
    return node.usage_status


def cleanup_status_for_node(node: ApiNode) -> str:
    if node.usage_status == "declared-only":
        return "cleanup-review"
    if node.usage_status == "provider-only":
        return "cleanup-review"
    return "not-a-cleanup-candidate"


def node_path(node: ApiNode, docs_root: Path | None = None) -> Path:
    docs_root = docs_root or API_DOCS_ROOT
    return docs_root / f"API - {filename_safe(api_endpoint_label(node))}.md"


def repo_node_path(repo: str, docs_root: Path | None = None) -> Path:
    base = (docs_root or API_DOCS_ROOT).parent / "repos"
    return base / f"{filename_safe(repo)}.md"


def domain_node_path(domain: str, docs_root: Path | None = None) -> Path:
    base = (docs_root or API_DOCS_ROOT).parent / "domains"
    return base / f"{filename_safe(domain)}.md"


def used_by_node_path(usage: AppUsage, docs_root: Path | None = None) -> Path:
    docs_root = docs_root or USED_BY_APP_DOCS_ROOT
    return docs_root / f"USED BY - tagby-app-2.0 - {filename_safe(used_by_display_name(usage))}.md"


def provider_node_path(provider: Provider) -> Path:
    if provider.system == "tagby-backend":
        return PROVIDED_BY_BACKEND_DOCS_ROOT / f"PROVIDED BY - tagby-backend - {filename_safe(provider_display_name(provider))}.md"
    return PROVIDED_BY_LEGACY_DOCS_ROOT / f"PROVIDED BY - tagby-api-2.0 - {filename_safe(provider_display_name(provider))}.md"


def render_node(node: ApiNode, generated_at: str) -> str:
    overview_block = render_api_overview(node)
    used_by_block = render_used_by(node)
    providers_block = render_providers(node)
    migration_block = render_migration_map(node)
    impact_block = render_impact(node)
    title = f"# [API] {api_endpoint_label(node)}"
    return f"""{title}

## Read First
<!-- AUTO:OVERVIEW_START -->
{overview_block}
<!-- AUTO:OVERVIEW_END -->

## Human Notes
- Purpose: TODO - agent draft needed
- Policy: TODO - confirm with owner when behavior changes
- Migration decision: TODO - confirm before moving behavior
- Delete decision: TODO - never delete from static analysis alone
- History: created by api_graph_harness at {generated_at}

## Used By
<!-- AUTO:USED_BY_START -->
{used_by_block}
<!-- AUTO:USED_BY_END -->

## Provided By
<!-- AUTO:PROVIDERS_START -->
{providers_block}
<!-- AUTO:PROVIDERS_END -->

## Migration Map
<!-- AUTO:MIGRATION_MAP_START -->
{migration_block}
<!-- AUTO:MIGRATION_MAP_END -->

## Change Impact
<!-- AUTO:IMPACT_START -->
{impact_block}
<!-- AUTO:IMPACT_END -->
"""


def render_compact_node(
    node: ApiNode,
    generated_at: str,
    human_notes: str | None = None,
    related_apis: list[RelatedApi] | None = None,
    docs_root: Path = API_DOCS_ROOT,
) -> str:
    human_notes = human_notes or default_human_notes(generated_at)
    title = f"# [API] {api_endpoint_label(node)}"
    return f"""{render_api_frontmatter(node, generated_at)}
{title}

## Summary
<!-- AUTO:SUMMARY_START -->
{render_compact_summary(node)}
<!-- AUTO:SUMMARY_END -->

## Graph Links
<!-- AUTO:GRAPH_LINKS_START -->
{render_graph_links(node, docs_root)}
<!-- AUTO:GRAPH_LINKS_END -->

## App Usage
<!-- AUTO:APP_USAGE_START -->
{render_compact_app_usage(node)}
<!-- AUTO:APP_USAGE_END -->

## Server Provider
<!-- AUTO:SERVER_PROVIDER_START -->
{render_compact_server_provider(node)}
<!-- AUTO:SERVER_PROVIDER_END -->

## Change Impact
<!-- AUTO:CHANGE_IMPACT_START -->
{render_compact_change_impact(node)}
<!-- AUTO:CHANGE_IMPACT_END -->

## Related APIs
<!-- AUTO:RELATED_APIS_START -->
{render_related_apis(related_apis or [], docs_root)}
<!-- AUTO:RELATED_APIS_END -->

## Side Effect Watch
<!-- AUTO:SIDE_EFFECT_WATCH_START -->
{render_side_effect_watch(node)}
<!-- AUTO:SIDE_EFFECT_WATCH_END -->

{human_notes}
"""


def yaml_string(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def yaml_list(values: list[str]) -> list[str]:
    return [f"  - {yaml_string(value)}" for value in values]


def yaml_list_field(name: str, values: list[str]) -> list[str]:
    if not values:
        return [f"{name}: []"]
    return [f"{name}:", *yaml_list(values)]


def render_api_frontmatter(node: ApiNode, generated_at: str) -> str:
    repos = repos_for_node(node)
    providers = provider_systems_label(node).split(", ") if provider_systems_label(node) != "not discovered" else []
    used_by = used_by_systems_label(node).split(", ") if used_by_systems_label(node) != "not discovered" else []
    tags = [
        "api",
        f"state/{api_current_state(node)}",
        f"domain/{api_domain(node)}",
    ]
    tags.extend(f"repo/{repo.replace('.', '-')}" for repo in repos)
    lines = [
        "---",
        "type: api",
        f"method: {yaml_string(node.http_method)}",
        f"path: {yaml_string(node.path)}",
        f"state: {yaml_string(api_current_state(node))}",
        f"domain: {yaml_string(api_domain(node))}",
        f"provider_status: {yaml_string(node.provider_status)}",
        f"migration_status: {yaml_string(node.migration_status)}",
        f"cleanup_status: {yaml_string(cleanup_status_for_node(node))}",
        f"usage_status: {yaml_string(node.usage_status)}",
        f"confidence: {yaml_string(node.confidence)}",
        *yaml_list_field("repos", repos),
        *yaml_list_field("providers", providers),
        *yaml_list_field("used_by", used_by),
        *yaml_list_field("tags", tags),
        f"generated_by: {yaml_string('api_graph_harness')}",
        f"generated_at: {yaml_string(generated_at)}",
        "---",
    ]
    return "\n".join(lines)


def render_graph_links(node: ApiNode, docs_root: Path = API_DOCS_ROOT) -> str:
    vault_root = docs_root.parent
    domain = api_domain(node)
    repos = repos_for_node(node)
    edge_links = [
        f"- {wiki_link(domain_node_path(domain, docs_root), 'domain: ' + domain, vault_root)}",
    ]
    edge_links.extend(
        f"- {wiki_link(repo_node_path(repo, docs_root), repo, vault_root)}"
        for repo in repos
    )
    lines = [
        "### Edges",
        *edge_links,
        "",
        "### Details",
        "| Type | Node | Why |",
        "| --- | --- | --- |",
        f"| `domain` | {wiki_link(domain_node_path(domain, docs_root), 'domain: ' + domain, vault_root)} | Endpoint first path segment |",
    ]
    if repos:
        for repo in repos:
            lines.append(f"| `repo` | {wiki_link(repo_node_path(repo, docs_root), repo, vault_root)} | API is used or provided by this repo |")
    else:
        lines.append("| `repo` | `not discovered` | No app/provider repo matched |")
    return "\n".join(lines)


def api_domain(node: ApiNode) -> str:
    parts = [part for part in normalize_no_slash(node.path).split("/") if part]
    return parts[0] if parts else "root"


def repos_for_node(node: ApiNode) -> list[str]:
    repos: list[str] = []
    if node.app_usages:
        repos.append("tagby-app-2.0")
    if node.backend_providers:
        repos.append("tagby-backend")
    if node.legacy_providers:
        repos.append("tagby-api-2.0")
    return repos


def render_compact_summary(node: ApiNode) -> str:
    return "\n".join(
        [
            "| Field | Value |",
            "| --- | --- |",
            f"| Name | {api_display_name(node)} |",
            f"| Method | `{node.http_method}` |",
            f"| Path | `{node.path}` |",
            f"| Current state | `{api_current_state(node)}` |",
            f"| Used by | `{used_by_systems_label(node)}` |",
            f"| Provided by | `{provider_systems_label(node)}` |",
            f"| Provider status | `{node.provider_status}` |",
            f"| Migration status | `{node.migration_status}` |",
            f"| Cleanup status | `{cleanup_status_for_node(node)}` |",
            f"| Confidence | `{node.confidence}` |",
        ]
    )


def render_compact_app_usage(node: ApiNode) -> str:
    if not node.app_usages:
        return "- tagby-app-2.0: not discovered"
    lines: list[str] = []
    for usage in node.app_usages:
        lines.extend(
            [
                "### tagby-app-2.0",
                f"- API client: `{usage.http_method or 'unknown'} {usage.api_class or 'unknown'}.{usage.api_method or 'not-found'}`",
                f"- API client file: `{usage.api_file or 'not-found'}`",
                f"- Repository method(s): {format_paths(usage.repository_methods)}",
                "- Repository caller(s):",
                format_paths_bullets(usage.repository_callers, indent=2),
                "- Business logic caller(s):",
                format_paths_bullets(usage.business_callers, indent=2),
                "- Screen/UI candidate(s):",
                format_paths_bullets(usage.screen_candidates, indent=2),
                f"- Usage status: `{usage.usage_status}`",
                "",
            ]
        )
    return "\n".join(lines).rstrip()


def render_compact_server_provider(node: ApiNode) -> str:
    lines = ["### tagby-backend"]
    lines.extend(format_compact_provider_lines(node.backend_providers))
    lines.extend(["", "### tagby-api-2.0"])
    lines.extend(format_compact_provider_lines(node.legacy_providers))
    return "\n".join(lines)


def render_compact_change_impact(node: ApiNode) -> str:
    app_screens = sorted({p for usage in node.app_usages for p in usage.screen_candidates})
    app_logic = sorted({p for usage in node.app_usages for p in usage.repository_callers + usage.business_callers})
    backend_paths = sorted({provider.file for provider in node.backend_providers})
    legacy_paths = sorted({provider.file for provider in node.legacy_providers})
    return "\n".join(
        [
            f"- Current state: `{api_current_state(node)}`",
            f"- Cleanup candidate: `{'review' if node.usage_status in {'declared-only', 'provider-only'} else 'none'}`",
            "",
            "### App screen impact",
            format_paths_bullets(app_screens),
            "",
            "### App logic impact",
            format_paths_bullets(app_logic),
            "",
            "### Backend impact",
            format_paths_bullets(backend_paths),
            "",
            "### Legacy impact",
            format_paths_bullets(legacy_paths),
            "",
            "### Migration/alias signal",
            render_compact_migration_signal(node),
        ]
    )


def render_compact_migration_signal(node: ApiNode) -> str:
    if not node.migration_links:
        return "- No migration or alias signal discovered."
    lines: list[str] = []
    for link in node.migration_links:
        if link.status == "legacy-not-found":
            lines.append("- Backend provider exists; no exact legacy provider was matched.")
        elif link.status == "backend-missing":
            lines.append("- Legacy provider exists; no backend counterpart was matched.")
        elif link.status == "exact-path-mapped":
            lines.append("- Same normalized path exists in both `tagby-api-2.0` and `tagby-backend`; check response compatibility before cleanup.")
        elif link.status == "migrated-via-app-wrapper":
            lines.append(f"- App flow appears migrated or aliased: `{link.counterpart_key}`.")
        else:
            lines.append(f"- `{link.status}`: {migration_next_check(link)}")
    return "\n".join(lines)


def render_related_apis(related_apis: list[RelatedApi], docs_root: Path = API_DOCS_ROOT) -> str:
    if not related_apis:
        return "- No active API relationship discovered."
    vault_root = docs_root.parent
    lines = [
        "| Relation | API | Why |",
        "| --- | --- | --- |",
    ]
    seen: set[tuple[str, str]] = set()
    for related in related_apis:
        key = (related.relation, related.node.key)
        if key in seen:
            continue
        seen.add(key)
        lines.append(
            f"| `{related.relation}` "
            f"| {wiki_link(node_path(related.node, docs_root), api_endpoint_label(related.node), vault_root)} "
            f"| {related.why} |"
        )
    return "\n".join(lines)


def render_side_effect_watch(node: ApiNode) -> str:
    return "\n".join(
        [
            "- [ ] Response field or type changed?",
            "- [ ] App DTO/model parsing affected?",
            "- [ ] Empty/error/loading state affected?",
            "- [ ] Screen-specific behavior affected?",
            "- [ ] Same behavior exists in both `tagby-api-2.0` and `tagby-backend`?",
            "- [ ] Alias or renamed endpoint needs confirmation?",
            f"- Provider status: `{node.provider_status}`",
            f"- Confidence: `{node.confidence}`",
        ]
    )


def format_compact_provider_lines(providers: list[Provider]) -> list[str]:
    if not providers:
        return ["- not discovered"]
    lines: list[str] = []
    for provider in providers:
        lines.extend(
            [
                f"- Route: `{','.join(provider.http_methods)} {provider.path}`",
                f"  - Handler: `{provider.symbol}`",
                f"  - Source: `{provider.file}`",
                f"  - Confidence: `{provider.confidence}`",
            ]
        )
    return lines


def default_human_notes(generated_at: str) -> str:
    return "\n".join(
        [
            "## Human Notes",
            "- Purpose: TODO",
            "- Policy: TODO",
            "- Migration decision: TODO",
            "- Delete decision: TODO",
            f"- History: created by api_graph_harness at {generated_at}",
        ]
    )


def extract_human_notes(existing: str) -> str | None:
    match = re.search(r"(^## Human Notes\s*\n.*?)(?=^## |\Z)", existing, flags=re.DOTALL | re.MULTILINE)
    if not match:
        return None
    return match.group(1).rstrip()


def related_api_map(nodes: list[ApiNode]) -> dict[str, list[RelatedApi]]:
    by_key = {node.key: node for node in nodes}
    by_match_key: dict[tuple[str, str], ApiNode] = {
        (node.http_method, normalize_match_key(node.path)): node for node in nodes
    }
    related: dict[str, list[RelatedApi]] = {node.key: [] for node in nodes}

    for node in nodes:
        for link in node.migration_links:
            counterpart = by_key.get(link.counterpart_key)
            if not counterpart or counterpart.key == node.key:
                continue
            add_related_pair(
                related,
                node,
                counterpart,
                "migration-counterpart",
                f"`{link.status}` from static migration scan",
            )

    for node in nodes:
        for alias_path in PROVIDER_PATH_ALIASES.get(normalize_match_key(node.path), []):
            counterpart = by_match_key.get((node.http_method, normalize_match_key(alias_path)))
            if not counterpart or counterpart.key == node.key:
                continue
            add_related_pair(
                related,
                node,
                counterpart,
                "provider-alias",
                "App endpoint maps to a different provider/API path",
            )

    for flow_nodes in app_flow_groups(nodes).values():
        if len(flow_nodes) < 2:
            continue
        for index, node in enumerate(flow_nodes):
            for counterpart in flow_nodes[index + 1 :]:
                add_related_pair(
                    related,
                    node,
                    counterpart,
                    "same-app-flow",
                    "Same app repository method",
                )

    return related


def add_related_pair(
    related: dict[str, list[RelatedApi]],
    left: ApiNode,
    right: ApiNode,
    relation: str,
    why: str,
) -> None:
    related.setdefault(left.key, []).append(RelatedApi(relation=relation, node=right, why=why))
    related.setdefault(right.key, []).append(RelatedApi(relation=relation, node=left, why=why))


def app_flow_groups(nodes: list[ApiNode]) -> dict[str, list[ApiNode]]:
    groups: dict[str, list[ApiNode]] = {}
    for node in nodes:
        keys: set[str] = set()
        for usage in node.app_usages:
            for method in usage.repository_methods:
                if method and method not in GENERIC_REPOSITORY_METHODS:
                    keys.add(f"repo:{method}")
        for key in keys:
            groups.setdefault(key, []).append(node)
    return {key: value for key, value in groups.items() if len(value) > 1}


def render_api_overview(node: ApiNode) -> str:
    used_by_links = ", ".join(wiki_link(used_by_node_path(usage), "tagby-app-2.0 - " + used_by_display_name(usage)) for usage in node.app_usages)
    backend_links = ", ".join(wiki_link(provider_node_path(provider), provider_display_name(provider)) for provider in node.backend_providers)
    legacy_links = ", ".join(wiki_link(provider_node_path(provider), provider_display_name(provider)) for provider in node.legacy_providers)
    current_state = api_current_state(node)
    cleanup_status = cleanup_status_for_node(node)
    return "\n".join(
        [
            "| Field | Value |",
            "| --- | --- |",
            f"| Name | {api_display_name(node)} |",
            f"| Method | `{node.http_method}` |",
            f"| Path | `{node.path}` |",
            f"| Current state | `{current_state}` |",
            f"| Provided by tagby-backend | {backend_links or '`not discovered`'} |",
            f"| Provided by tagby-api-2.0 | {legacy_links or '`not discovered`'} |",
            f"| Used by | {used_by_links or '`not discovered`'} |",
            f"| Provider status | `{node.provider_status}` |",
            f"| Migration status | `{node.migration_status}` |",
            f"| Usage status | `{node.usage_status}` |",
            f"| Cleanup status | `{cleanup_status}` |",
            f"| Confidence | `{node.confidence}` |",
        ]
    )


def render_used_by(node: ApiNode) -> str:
    if not node.app_usages:
        return "- tagby-app-2.0: not discovered"
    lines = []
    for usage in node.app_usages:
        lines.extend(
            [
                f"### {wiki_link(used_by_node_path(usage), '[USED BY] tagby-app-2.0 - ' + used_by_display_name(usage))}",
                f"- ApiPaths: `{usage.path_const}` -> `{usage.path}`",
                f"- API client: `{usage.http_method or 'unknown'} {usage.api_class or 'unknown'}.{usage.api_method or 'not-found'}`",
                f"- API client file: `{usage.api_file or 'not-found'}`",
                f"- Client/Repository methods: {format_paths(usage.repository_methods)}",
                f"- Screen audit: `{usage.screen_audit_file or 'not configured'}`",
                "- Client/Repository callers:",
                format_paths_bullets(usage.repository_callers, indent=2),
                "- Feature logic callers:",
                format_paths_bullets(usage.business_callers, indent=2),
                "- UI entrypoints:",
                format_paths_bullets(usage.screen_candidates, indent=2),
                f"- Usage status: `{usage.usage_status}`",
                f"- Confidence: `{usage.confidence}`",
                "",
            ]
        )
    return "\n".join(lines)


def render_providers(node: ApiNode) -> str:
    lines = [
        f"- Provider status: `{node.provider_status}`",
        f"- Migration status: `{node.migration_status}`",
        f"- Confidence: `{node.confidence}`",
        "",
        "### tagby-api-2.0",
    ]
    lines.extend(format_provider_lines(node.legacy_providers))
    lines.extend(["", "### tagby-backend"])
    lines.extend(format_provider_lines(node.backend_providers))
    return "\n".join(lines)


def render_migration_map(node: ApiNode) -> str:
    if not node.migration_links:
        return "- migration link: not discovered"
    lines: list[str] = []
    for link in node.migration_links:
        counterpart = (
            "`not discovered`"
            if link.counterpart_path == "not discovered"
            else wiki_link(node_path(ApiNode(path=link.counterpart_path, http_method=link.counterpart_key.split(" ", 1)[0])), "[API] " + link.counterpart_key)
        )
        lines.extend(
            [
                f"- Status: `{link.status}`",
                f"  - Direction: `{link.direction}`",
                f"  - Counterpart: {counterpart}",
                f"  - Meaning: {migration_meaning(link)}",
                f"  - Next check: {migration_next_check(link)}",
                f"  - Evidence: {link.evidence}",
                f"  - Confidence: `{link.confidence}`",
            ]
        )
    return "\n".join(lines)


def migration_meaning(link: MigrationLink) -> str:
    meanings = {
        "exact-path-mapped": "Legacy and backend expose the same normalized API path.",
        "migrated-via-app-wrapper": "The app appears to flow through a backend-backed repository wrapper instead of the legacy Retrofit declaration.",
        "backend-missing": "A legacy API is still used or declared, but no backend counterpart was found by static scan.",
        "legacy-not-found": "A backend API exists, but no exact legacy counterpart was found by static scan.",
    }
    return meanings.get(link.status, "Static analysis found a migration relationship that needs review.")


def migration_next_check(link: MigrationLink) -> str:
    checks = {
        "exact-path-mapped": "Confirm response compatibility before removing either provider.",
        "migrated-via-app-wrapper": "Confirm legacy behavior is fully covered before deleting legacy Retrofit declarations or providers.",
        "backend-missing": "Decide whether to implement/migrate this endpoint in tagby-backend or intentionally keep it on tagby-api-2.0.",
        "legacy-not-found": "Confirm whether this is a new backend-only API or a migrated legacy behavior with a renamed path.",
    }
    return checks.get(link.status, "Review with the owning developer before migration or cleanup.")


def render_impact(node: ApiNode) -> str:
    app_paths = sorted({p for usage in node.app_usages for p in usage.repository_callers + usage.business_callers + usage.screen_candidates})
    backend_paths = sorted({provider.file for provider in node.backend_providers})
    legacy_paths = sorted({provider.file for provider in node.legacy_providers})
    cleanup = "review" if node.usage_status in {"declared-only", "provider-only"} else "none"
    return "\n".join(
        [
            f"- Cleanup candidate: `{cleanup}`",
            "- Required before change: ask human owner if migration/delete decision is not filled",
            "",
            "### Client/UI impact",
            format_paths_bullets(app_paths),
            "",
            "### Backend impact",
            format_paths_bullets(backend_paths),
            "",
            "### Legacy impact",
            format_paths_bullets(legacy_paths),
        ]
    )


def format_provider_lines(providers: list[Provider]) -> list[str]:
    if not providers:
        return ["- not discovered"]
    lines: list[str] = []
    for provider in providers:
        lines.extend(
            [
                f"- {wiki_link(provider_node_path(provider), provider_display_name(provider))}",
                f"  - Route: `{','.join(provider.http_methods)} {provider.path}`",
                f"  - Source: `{provider.file}`",
                f"  - Confidence: `{provider.confidence}`",
            ]
        )
    return lines


def format_paths(paths: list[str]) -> str:
    if not paths:
        return "`not discovered`"
    return ", ".join(f"`{path}`" for path in paths[:12])


def format_paths_bullets(paths: list[str], indent: int = 0) -> str:
    prefix = " " * indent
    if not paths:
        return f"{prefix}- not discovered"
    return "\n".join(f"{prefix}- `{path}`" for path in paths[:12])


def replace_auto_block(existing: str, name: str, content: str) -> str:
    start = f"<!-- AUTO:{name}_START -->"
    end = f"<!-- AUTO:{name}_END -->"
    pattern = re.compile(rf"{re.escape(start)}.*?{re.escape(end)}", re.DOTALL)
    replacement = f"{start}\n{content}\n{end}"
    if pattern.search(existing):
        return pattern.sub(replacement, existing)
    return existing.rstrip() + "\n\n" + replacement + "\n"


def update_existing_node(existing: str, node: ApiNode) -> str:
    updated = replace_auto_block(existing, "OVERVIEW", render_api_overview(node))
    updated = upsert_named_auto_section(
        updated,
        old_heading="## App Usage Auto",
        old_name="APP_USAGE",
        new_heading="## Used By",
        new_name="USED_BY",
        content=render_used_by(node),
    )
    updated = updated.replace("## Providers Auto", "## Provided By")
    updated = replace_auto_block(updated, "PROVIDERS", render_providers(node))
    updated = upsert_migration_map_block(updated, node)
    updated = replace_auto_block(updated, "IMPACT", render_impact(node))
    return updated


def upsert_named_auto_section(
    existing: str,
    old_heading: str,
    old_name: str,
    new_heading: str,
    new_name: str,
    content: str,
) -> str:
    new_block = f"{new_heading}\n<!-- AUTO:{new_name}_START -->\n{content}\n<!-- AUTO:{new_name}_END -->"
    old_pattern = re.compile(
        rf"{re.escape(old_heading)}\s*\n<!-- AUTO:{old_name}_START -->.*?<!-- AUTO:{old_name}_END -->",
        re.DOTALL,
    )
    if old_pattern.search(existing):
        return old_pattern.sub(new_block, existing)
    new_pattern = re.compile(
        rf"{re.escape(new_heading)}\s*\n<!-- AUTO:{new_name}_START -->.*?<!-- AUTO:{new_name}_END -->",
        re.DOTALL,
    )
    if new_pattern.search(existing):
        return new_pattern.sub(new_block, existing)
    return existing.rstrip() + "\n\n" + new_block + "\n"


def upsert_migration_map_block(existing: str, node: ApiNode) -> str:
    content = render_migration_map(node)
    if "AUTO:MIGRATION_MAP_START" in existing:
        return replace_auto_block(existing, "MIGRATION_MAP", content)
    block = f"""## Migration Map
<!-- AUTO:MIGRATION_MAP_START -->
{content}
<!-- AUTO:MIGRATION_MAP_END -->

"""
    impact_heading = "\n## Change Impact"
    if impact_heading in existing:
        return existing.replace(impact_heading, "\n" + block + "## Change Impact", 1)
    return existing.rstrip() + "\n\n" + block


def render_app_usage_detail(usage: AppUsage, api_node: ApiNode, generated_at: str) -> str:
    api_link = wiki_link(node_path(api_node), "[API] " + api_endpoint_label(api_node))
    display_name = used_by_display_name(usage)
    return f"""# [USED BY:tagby-app-2.0] {display_name}

## Read First
<!-- AUTO:DETAILS_START -->
| Field | Value |
| --- | --- |
| API | {api_link} |
| ApiPaths | `{usage.path_const}` -> `{usage.path}` |
| API client | `{usage.http_method or 'unknown'} {usage.api_class or 'unknown'}.{usage.api_method or 'not-found'}` |
| API client file | `{usage.api_file or 'not-found'}` |
| Client/Repository methods | {format_paths(usage.repository_methods)} |
| Screen audit | `{usage.screen_audit_file or 'not configured'}` |
| Usage status | `{usage.usage_status}` |
| Confidence | `{usage.confidence}` |
<!-- AUTO:DETAILS_END -->

## Human Notes
- Role: TODO - agent draft needed
- Screen confirmation: TODO
- History: created by api_graph_harness at {generated_at}

## Client/Repository Callers
<!-- AUTO:REPOSITORY_CALLERS_START -->
{format_paths_bullets(usage.repository_callers)}
<!-- AUTO:REPOSITORY_CALLERS_END -->

## Feature Logic Callers
<!-- AUTO:BUSINESS_CALLERS_START -->
{format_paths_bullets(usage.business_callers)}
<!-- AUTO:BUSINESS_CALLERS_END -->

## UI Entrypoints
<!-- AUTO:SCREEN_CANDIDATES_START -->
{format_paths_bullets(usage.screen_candidates)}
<!-- AUTO:SCREEN_CANDIDATES_END -->
"""


def render_provider_detail(provider: Provider, api_node: ApiNode, generated_at: str) -> str:
    api_link = wiki_link(node_path(api_node), "[API] " + api_endpoint_label(api_node))
    display_name = provider_display_name(provider)
    return f"""# [PROVIDED BY:{provider.system}] {display_name}

## Read First
<!-- AUTO:DETAILS_START -->
| Field | Value |
| --- | --- |
| API | {api_link} |
| System | `{provider.system}` |
| Route | `{','.join(provider.http_methods)} {provider.path}` |
| Symbol | `{provider.symbol}` |
| Source | `{provider.file}` |
| Confidence | `{provider.confidence}` |
<!-- AUTO:DETAILS_END -->

## Human Notes
- Role: TODO - agent draft needed
- Migration notes: TODO
- History: created by api_graph_harness at {generated_at}
"""


def update_existing_detail(existing: str, content: str) -> str:
    updated = existing
    for block_name in ["DETAILS", "REPOSITORY_CALLERS", "BUSINESS_CALLERS", "SCREEN_CANDIDATES"]:
        match = re.search(rf"<!-- AUTO:{block_name}_START -->(.*?)<!-- AUTO:{block_name}_END -->", content, re.DOTALL)
        if match:
            updated = replace_auto_block(updated, block_name, match.group(1).strip("\n"))
    return updated


def write_nodes(nodes: list[ApiNode], approved_by: str | None, docs_root: Path = API_DOCS_ROOT) -> list[Path]:
    if not approved_by:
        raise PermissionError("writes require --approved-by <person-or-agent>")
    for root in [docs_root, USED_BY_APP_DOCS_ROOT, PROVIDED_BY_LEGACY_DOCS_ROOT, PROVIDED_BY_BACKEND_DOCS_ROOT]:
        root.mkdir(parents=True, exist_ok=True)
    generated_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    written: list[Path] = []
    for node in nodes:
        path = node_path(node, docs_root)
        if path.exists():
            content = update_existing_node(read_text(path), node)
        else:
            content = render_node(node, generated_at)
        path.write_text(content, encoding="utf-8")
        written.append(path)
        written.extend(write_related_nodes(node, generated_at))
    return written


def write_compact_nodes(nodes: list[ApiNode], approved_by: str | None, docs_root: Path = API_DOCS_ROOT) -> list[Path]:
    if not approved_by:
        raise PermissionError("writes require --approved-by <person-or-agent>")
    docs_root.mkdir(parents=True, exist_ok=True)
    (docs_root.parent / "repos").mkdir(parents=True, exist_ok=True)
    (docs_root.parent / "domains").mkdir(parents=True, exist_ok=True)
    generated_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    related = related_api_map(nodes)
    written: list[Path] = []
    for node in nodes:
        path = node_path(node, docs_root)
        human_notes = extract_human_notes(read_text(path)) if path.exists() else None
        path.write_text(
            render_compact_node(node, generated_at, human_notes, related.get(node.key, []), docs_root),
            encoding="utf-8",
        )
        written.append(path)
    written.extend(write_compact_hubs(nodes, docs_root, generated_at))
    return written


def write_compact_hubs(nodes: list[ApiNode], docs_root: Path, generated_at: str) -> list[Path]:
    written: list[Path] = []
    repos = sorted({repo for node in nodes for repo in repos_for_node(node)})
    domains = sorted({api_domain(node) for node in nodes})
    for repo in repos:
        path = repo_node_path(repo, docs_root)
        path.write_text(render_repo_hub(repo, generated_at), encoding="utf-8")
        written.append(path)
    for domain in domains:
        path = domain_node_path(domain, docs_root)
        path.write_text(render_domain_hub(domain, generated_at), encoding="utf-8")
        written.append(path)
    return written


def render_repo_hub(repo: str, generated_at: str) -> str:
    return "\n".join(
        [
            "---",
            "type: repo",
            f"repo: {yaml_string(repo)}",
            *yaml_list_field("tags", ["repo", f"repo/{repo.replace('.', '-')}"]),
            f"generated_by: {yaml_string('api_graph_harness')}",
            f"generated_at: {yaml_string(generated_at)}",
            "---",
            f"# [REPO] {repo}",
            "",
            "Generated connector node for Obsidian Graph view.",
            "",
            "Use backlinks to inspect API nodes used or provided by this repo.",
            "",
            f"- History: created by api_graph_harness at {generated_at}",
            "",
        ]
    )


def render_domain_hub(domain: str, generated_at: str) -> str:
    return "\n".join(
        [
            "---",
            "type: domain",
            f"domain: {yaml_string(domain)}",
            *yaml_list_field("tags", ["domain", f"domain/{domain}"]),
            f"generated_by: {yaml_string('api_graph_harness')}",
            f"generated_at: {yaml_string(generated_at)}",
            "---",
            f"# [DOMAIN] {domain}",
            "",
            "Generated connector node for Obsidian Graph view.",
            "",
            "Use backlinks to inspect API nodes in this endpoint domain.",
            "",
            f"- History: created by api_graph_harness at {generated_at}",
            "",
        ]
    )


def write_related_nodes(node: ApiNode, generated_at: str) -> list[Path]:
    written: list[Path] = []
    for usage in node.app_usages:
        path = used_by_node_path(usage)
        content = render_app_usage_detail(usage, node, generated_at)
        if path.exists():
            content = update_existing_detail(read_text(path), content)
        path.write_text(content, encoding="utf-8")
        written.append(path)
    for provider in node.legacy_providers + node.backend_providers:
        path = provider_node_path(provider)
        content = render_provider_detail(provider, node, generated_at)
        if path.exists():
            content = update_existing_detail(read_text(path), content)
        path.write_text(content, encoding="utf-8")
        written.append(path)
    return written


def reports_root_for_scope(scope: str, reports_root: Path = REPORTS_ROOT) -> Path:
    if scope in {"target", "inventory"}:
        return reports_root
    return reports_root / scope


def report_api_label(node: ApiNode, link_nodes: bool = True) -> str:
    label = "[API] " + api_endpoint_label(node)
    if link_nodes:
        return wiki_link(node_path(node), label)
    return f"`{label}`"


def write_reports(
    nodes: list[ApiNode],
    approved_by: str | None,
    reports_root: Path = REPORTS_ROOT,
    link_nodes: bool = True,
) -> list[Path]:
    if not approved_by:
        raise PermissionError("writes require --approved-by <person-or-agent>")
    reports_root.mkdir(parents=True, exist_ok=True)
    reports = [
        write_active_api_report(nodes, reports_root, link_nodes),
        write_app_provider_missing_report(nodes, reports_root, link_nodes),
        write_cleanup_report(nodes, reports_root, link_nodes),
        write_migration_report(nodes, reports_root, link_nodes),
        write_deprecated_report(nodes, reports_root, link_nodes),
        write_provider_inventory_report(nodes, reports_root),
    ]
    return reports


def write_active_api_report(nodes: list[ApiNode], reports_root: Path, link_nodes: bool = True) -> Path:
    path = reports_root / "active-api-review.md"
    lines = [
        "# Active API Review",
        "",
        "Generated by api_graph_harness. APIs with discovered client usage.",
        "",
        "| API | Used by | Provided by | Current state | UI entrypoints | Confidence |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for node in nodes:
        if node.usage_status != "used":
            continue
        providers = provider_systems_label(node)
        ui_count = sum(len(usage.screen_candidates) for usage in node.app_usages)
        lines.append(
            f"| {report_api_label(node, link_nodes)} "
            f"| `{used_by_systems_label(node)}` "
            f"| `{providers}` "
            f"| `{api_current_state(node)}` "
            f"| `{ui_count}` "
            f"| `{node.confidence}` |"
        )
    if len(lines) == 5:
        lines.append("| `none` | `none` | `none` | `none` | `0` | `none` |")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def write_app_provider_missing_report(nodes: list[ApiNode], reports_root: Path, link_nodes: bool = True) -> Path:
    path = reports_root / "app-provider-missing.md"
    lines = [
        "# App Provider Missing",
        "",
        "Generated by api_graph_harness. App-used APIs where no provider route was matched.",
        "",
        "| API | App call | App usage evidence | Provider gap | Track next |",
        "| --- | --- | --- | --- | --- |",
    ]
    found = False
    for node in nodes:
        if node.provider_status != "app-only":
            continue
        found = True
        for usage in node.app_usages or [None]:
            client = (
                f"{usage.http_method or 'unknown'} {usage.api_class or 'unknown'}.{usage.api_method or 'not-found'}"
                if usage
                else "not discovered"
            )
            methods = usage.repository_methods if usage and usage.repository_methods else []
            callers = usage.repository_callers if usage else []
            business_callers = usage.business_callers if usage else []
            screens = usage.screen_candidates if usage else []
            reason = provider_missing_reason(node)
            lines.append(
                f"| {report_api_label(node, link_nodes)} "
                f"| `{client}`; repo {format_inline_list(methods)} "
                f"| {format_report_evidence(screens, business_callers, callers)} "
                f"| no provider matched; `{reason}` "
                f"| Trace `{node.path}` in `tagby-backend` and `tagby-api-2.0`; then mark as scanner miss, external, or cleanup. |"
            )
    if not found:
        lines.append("| `none` | `none` | `none` | `none` | No app-provider mismatch discovered. |")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def format_inline_list(items: list[str]) -> str:
    if not items:
        return "`not discovered`"
    return ", ".join(f"`{item}`" for item in items[:2])


def format_report_evidence(
    screens: list[str],
    business_callers: list[str],
    repository_callers: list[str],
) -> str:
    if screens:
        return "UI: " + format_inline_list(screens)
    if business_callers:
        return "logic: " + format_inline_list(business_callers)
    if repository_callers:
        return "repo caller: " + format_inline_list(repository_callers)
    return "`not discovered`"


def write_cleanup_report(nodes: list[ApiNode], reports_root: Path, link_nodes: bool = True) -> Path:
    path = reports_root / "cleanup-review.md"
    lines = [
        "# Cleanup Review",
        "",
        "Generated by api_graph_harness. Review before deleting API clients, providers, routes, or legacy code.",
        "",
        "| API | Current state | Used by | Provided by | Next check |",
        "| --- | --- | --- | --- | --- |",
    ]
    for node in nodes:
        if node.provider_status == "app-only":
            lines.append(
                cleanup_report_row(
                    node,
                    "API is used by a client, but no provider was discovered. Confirm route/provider before cleanup.",
                    link_nodes,
                )
            )
    for node in nodes:
        if node.usage_status in {"declared-only", "provider-only"}:
            next_check = "Confirm it is unused across app/web/admin before deleting declarations or providers."
            lines.append(cleanup_report_row(node, next_check, link_nodes))
    if len(lines) == 5:
        lines.append("| `none` | `none` | `none` | `none` | No cleanup candidate discovered. |")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def cleanup_report_row(node: ApiNode, next_check: str, link_nodes: bool = True) -> str:
    return (
        f"| {report_api_label(node, link_nodes)} "
        f"| `{api_current_state(node)}` "
        f"| `{used_by_systems_label(node)}` "
        f"| `{provider_systems_label(node)}` "
        f"| {next_check} |"
    )


def used_by_systems_label(node: ApiNode) -> str:
    return "tagby-app-2.0" if node.app_usages else "not discovered"


def provider_systems_label(node: ApiNode) -> str:
    providers = []
    if node.backend_providers:
        providers.append("tagby-backend")
    if node.legacy_providers:
        providers.append("tagby-api-2.0")
    return ", ".join(providers) or "not discovered"


def provider_missing_reason(node: ApiNode) -> str:
    if any("{" in usage.path or "}" in usage.path for usage in node.app_usages):
        return "path-param-normalization-or-provider-scan-needed"
    if any(usage.path.endswith("/") for usage in node.app_usages):
        return "trailing-slash-or-router-prefix-mismatch"
    return "provider-not-discovered"


def write_migration_report(nodes: list[ApiNode], reports_root: Path, link_nodes: bool = True) -> Path:
    path = reports_root / "migration-review.md"
    lines = [
        "# Migration Review",
        "",
        "Generated by api_graph_harness. Use this to review tagby-api-2.0 to tagby-backend migration state.",
        "",
        "| API | Migration status | Counterpart | Meaning | Next check |",
        "| --- | --- | --- | --- | --- |",
    ]
    for node in nodes:
        for link in node.migration_links:
            counterpart = link.counterpart_key if link.counterpart_key != "not discovered" else "not discovered"
            lines.append(
                f"| {report_api_label(node, link_nodes)} "
                f"| `{link.status}` "
                f"| `{counterpart}` "
                f"| {migration_meaning(link)} "
                f"| {migration_next_check(link)} |"
            )
    if len(lines) == 5:
        lines.append("| `none` | `none` | `none` | No migration relationship discovered. | No action. |")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def write_deprecated_report(nodes: list[ApiNode], reports_root: Path, link_nodes: bool = True) -> Path:
    path = reports_root / "deprecated-review.md"
    lines = [
        "# Deprecated Review",
        "",
        "Generated by api_graph_harness. Review legacy/deprecated-looking APIs before removal.",
        "",
        "| API | Signal | Current state | Next check |",
        "| --- | --- | --- | --- |",
    ]
    for node in nodes:
        if node.legacy_providers and node.usage_status == "declared-only":
            lines.append(
                f"| {report_api_label(node, link_nodes)} "
                f"| `legacy-provider + declared-but-unused` "
                f"| `{api_current_state(node)}` "
                f"| Confirm no app/web/admin/client calls remain, then decide whether to remove legacy provider and API client declaration. |"
            )
        elif node.legacy_providers and not node.backend_providers:
            lines.append(
                f"| {report_api_label(node, link_nodes)} "
                f"| `legacy-only` "
                f"| `{api_current_state(node)}` "
                f"| Decide whether this should migrate to tagby-backend or intentionally stay on tagby-api-2.0. |"
            )
    if len(lines) == 5:
        lines.append("| `none` | `none` | `none` | No deprecated review candidate discovered. |")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def write_provider_inventory_report(nodes: list[ApiNode], reports_root: Path) -> Path:
    path = reports_root / "provider-inventory.md"
    lines = [
        "# Provider Inventory",
        "",
        "Generated by api_graph_harness. Provider routes discovered in tagby-api-2.0 and tagby-backend.",
        "",
        "| Provider | Method | Path | Handler | File | Used by client? |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for node in nodes:
        for provider in node.legacy_providers + node.backend_providers:
            lines.append(
                f"| `{provider.system}` "
                f"| `{','.join(provider.http_methods)}` "
                f"| `{provider.path}` "
                f"| `{provider.symbol}` "
                f"| `{provider.file}` "
                f"| `{'yes' if node.app_usages else 'no'}` |"
            )
    if len(lines) == 5:
        lines.append("| `none` | `none` | `none` | `none` | `none` | `no` |")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def missing_nodes(nodes: list[ApiNode], docs_root: Path = API_DOCS_ROOT) -> list[ApiNode]:
    return [node for node in nodes if not node_path(node, docs_root).exists()]


def required_node_paths(nodes: list[ApiNode], docs_root: Path = API_DOCS_ROOT, node_mode: str = "full") -> list[Path]:
    paths: list[Path] = []
    for node in nodes:
        paths.append(node_path(node, docs_root))
        if node_mode == "compact":
            continue
        paths.extend(used_by_node_path(usage) for usage in node.app_usages)
        paths.extend(provider_node_path(provider) for provider in node.legacy_providers + node.backend_providers)
    if node_mode == "compact":
        paths.extend(repo_node_path(repo, docs_root) for repo in sorted({repo for node in nodes for repo in repos_for_node(node)}))
        paths.extend(domain_node_path(domain, docs_root) for domain in sorted({api_domain(node) for node in nodes}))
    return paths


def missing_graph_paths(nodes: list[ApiNode], docs_root: Path = API_DOCS_ROOT, node_mode: str = "full") -> list[Path]:
    return [path for path in required_node_paths(nodes, docs_root, node_mode) if not path.exists()]


def filter_nodes(nodes: list[ApiNode], api_path: str | None, method: str | None = None) -> list[ApiNode]:
    if not api_path:
        return nodes
    wanted_path = normalize_no_slash(api_path)
    wanted_method = method.upper() if method else None
    return [
        node
        for node in nodes
        if normalize_no_slash(node.path) == wanted_path and (wanted_method is None or node.http_method == wanted_method)
    ]


def preflight_status(nodes: list[ApiNode], docs_root: Path = API_DOCS_ROOT) -> dict[str, object]:
    if not nodes:
        return {
            "status": "not-discovered",
            "requires_human": True,
            "message": "No code-backed API candidate was discovered. Ask a human owner before creating or changing docs.",
            "nodes": [],
        }
    missing = missing_graph_paths(nodes, docs_root)
    if missing:
        return {
            "status": "missing-node",
            "requires_human": True,
            "message": "Code-backed API candidate exists, but one or more Obsidian graph nodes are missing. Ask for approval before writing.",
            "nodes": [node_to_dict(node) for node in nodes],
            "missing_paths": [str(path) for path in missing],
            "write_command": "python3 tools/api_graph_harness/api_graph_harness.py write --api <path> --approved-by <name>",
        }
    return {
        "status": "ready",
        "requires_human": False,
        "message": "Obsidian API node exists. Read it before changing related code.",
        "nodes": [node_to_dict(node) for node in nodes],
    }


def print_preflight(result: dict[str, object]) -> None:
    print(f"preflight status: {result['status']}")
    print(f"requires human: {str(result['requires_human']).lower()}")
    print(result["message"])
    if result.get("write_command"):
        print(result["write_command"])
    if result.get("missing_paths"):
        print("missing graph nodes:")
        for path in result["missing_paths"]:
            print(f"- {path}")
    for node in result.get("nodes", []):
        if not isinstance(node, dict):
            continue
        print(
            f"- {node['key']} "
            f"provider={node['provider_status']} migration={node['migration_status']} "
            f"usage={node['usage_status']} confidence={node['confidence']}"
        )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["scan", "check", "preflight", "write"])
    parser.add_argument(
        "--scope",
        choices=["target", "active", "review", "inventory", "all"],
        default="target",
        help="target writes the initial Mission/Campaign set; active writes client-used APIs; review writes human-review APIs; inventory writes reports only; all scans every discovered API",
    )
    parser.add_argument("--api", help="limit scan/check/preflight/write to one API path")
    parser.add_argument("--method", help="optional HTTP method filter used with --api")
    parser.add_argument(
        "--config",
        help="optional graph config JSON; defaults to api_graph_config.json when present",
    )
    parser.add_argument("--approved-by", help="required for write; records human/agent approval")
    parser.add_argument(
        "--node-mode",
        choices=["full", "compact"],
        default="full",
        help="full writes API, used-by, and provided-by nodes; compact writes API nodes only",
    )
    parser.add_argument(
        "--reports-only",
        action="store_true",
        help="with write, update scoped reports without creating or updating graph nodes",
    )
    parser.add_argument("--json", action="store_true", help="emit graph JSON for scan/check")
    args = parser.parse_args(argv)

    apply_graph_config(load_graph_config(resolve_config_path(args.config)))

    graph_scope = "all" if args.api or args.command == "preflight" else args.scope
    nodes = filter_nodes(build_graph(scope=graph_scope), args.api, args.method)
    if args.command == "scan":
        print(json.dumps([node_to_dict(node) for node in nodes], ensure_ascii=False, indent=2))
        return 0

    if args.command == "preflight":
        result = preflight_status(nodes)
        if args.json:
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            print_preflight(result)
        return 1 if result["requires_human"] else 0

    missing = missing_nodes(nodes)
    missing_graph = missing_graph_paths(nodes, node_mode=args.node_mode)
    if args.command == "check":
        if args.json:
            print(
                json.dumps(
                    {
                        "missing_nodes": [node.key for node in missing],
                        "missing_graph_paths": [str(path) for path in missing_graph],
                    },
                    ensure_ascii=False,
                    indent=2,
                )
            )
        elif missing_graph:
            print("Missing graph nodes:")
            for node in missing:
                print(f"- {node.key} -> {node_path(node)}")
            for path in missing_graph:
                if path not in {node_path(node) for node in missing}:
                    print(f"- {path}")
            print("Run write only after human approval: --approved-by <name>")
        return 1 if missing_graph else 0

    if args.command == "write":
        if args.api and not nodes:
            print(f"no code-backed API candidate found for --api {args.api}", file=sys.stderr)
            print("Ask a human owner before creating an unverified node.", file=sys.stderr)
            return 1
        if args.api and args.reports_only:
            print("--reports-only cannot be combined with --api", file=sys.stderr)
            return 2
        try:
            if args.scope == "inventory" and not args.api:
                if not args.approved_by:
                    raise PermissionError("writes require --approved-by <person-or-agent>")
                written = []
                REPORTS_ROOT.mkdir(parents=True, exist_ok=True)
                reports = [write_provider_inventory_report(nodes, REPORTS_ROOT)]
            elif args.reports_only:
                written = []
                reports = write_reports(
                    nodes,
                    args.approved_by,
                    reports_root_for_scope(args.scope),
                    link_nodes=False,
                )
            else:
                written = (
                    write_compact_nodes(nodes, args.approved_by)
                    if args.node_mode == "compact"
                    else write_nodes(nodes, args.approved_by)
                )
                reports = [] if args.api else write_reports(nodes, args.approved_by, reports_root_for_scope(args.scope))
        except PermissionError as exc:
            print(str(exc), file=sys.stderr)
            return 2
        print(f"wrote {len(written)} graph nodes")
        for report in reports:
            print(f"wrote report: {report}")
        return 0
    return 1


def node_to_dict(node: ApiNode) -> dict[str, object]:
    return {
        "key": node.key,
        "path": node.path,
        "http_method": node.http_method,
        "provider_status": node.provider_status,
        "migration_status": node.migration_status,
        "usage_status": node.usage_status,
        "confidence": node.confidence,
        "app_usages": [usage.__dict__ for usage in node.app_usages],
        "legacy_providers": [provider.__dict__ for provider in node.legacy_providers],
        "backend_providers": [provider.__dict__ for provider in node.backend_providers],
        "migration_links": [link.__dict__ for link in node.migration_links],
    }


if __name__ == "__main__":
    raise SystemExit(main())
