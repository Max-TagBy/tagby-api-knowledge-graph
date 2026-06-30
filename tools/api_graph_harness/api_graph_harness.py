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
ADMIN_FRONT_ROOT = ROOT / "tagby-admin-front"
TAGBY_FRONTEND_ROOT = ROOT / "tagby-frontend"
TAGBY_COMMERCE_ROOT = ROOT / "tagby-commerce-2.0"
TAGBY_ASYNC_ROOT = ROOT / "tagby-async-2.0"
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
    admin_front_root: Path | None = None
    tagby_frontend_root: Path | None = None
    tagby_commerce_root: Path | None = None
    tagby_async_root: Path | None = None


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
            admin_front_root=ADMIN_FRONT_ROOT,
            tagby_frontend_root=TAGBY_FRONTEND_ROOT,
            tagby_commerce_root=TAGBY_COMMERCE_ROOT,
            tagby_async_root=TAGBY_ASYNC_ROOT,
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
        admin_front_root=config_path(repos.get("tagby-admin-front"), ROOT / "tagby-admin-front")
        if repos.get("tagby-admin-front") or (ROOT / "tagby-admin-front").exists()
        else None,
        tagby_frontend_root=config_path(repos.get("tagby-frontend"), ROOT / "tagby-frontend")
        if repos.get("tagby-frontend") or (ROOT / "tagby-frontend").exists()
        else None,
        tagby_commerce_root=config_path(repos.get("tagby-commerce-2.0"), ROOT / "tagby-commerce-2.0")
        if repos.get("tagby-commerce-2.0") or (ROOT / "tagby-commerce-2.0").exists()
        else None,
        tagby_async_root=config_path(repos.get("tagby-async-2.0"), ROOT / "tagby-async-2.0")
        if repos.get("tagby-async-2.0") or (ROOT / "tagby-async-2.0").exists()
        else None,
    )


def apply_graph_config(config: GraphConfig) -> None:
    global ROOT
    global APP_ROOT
    global LEGACY_ROOT
    global BACKEND_ROOT
    global ADMIN_FRONT_ROOT
    global TAGBY_FRONTEND_ROOT
    global TAGBY_COMMERCE_ROOT
    global TAGBY_ASYNC_ROOT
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
    ADMIN_FRONT_ROOT = config.admin_front_root or ROOT / "tagby-admin-front"
    TAGBY_FRONTEND_ROOT = config.tagby_frontend_root or ROOT / "tagby-frontend"
    TAGBY_COMMERCE_ROOT = config.tagby_commerce_root or ROOT / "tagby-commerce-2.0"
    TAGBY_ASYNC_ROOT = config.tagby_async_root or ROOT / "tagby-async-2.0"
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

ADMIN_ROUTE_AUDIT_CACHE: dict[str, object] | None = None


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
    repo_name: str = "tagby-app-2.0"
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
    other_providers: list[Provider] = field(default_factory=list)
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


def scan_admin_front(root: Path | None = None) -> dict[str, list[AppUsage]]:
    root = root or ADMIN_FRONT_ROOT
    if not root or not root.exists():
        return {}

    usages_by_path: dict[str, list[AppUsage]] = {}
    source_files = list(iter_files(root / "src", ".js")) + list(iter_files(root / "src", ".vue"))
    for path in source_files:
        path_parts = set(path.relative_to(root).parts)
        if "@fake-db" in path_parts or "example" in path_parts:
            continue
        text = strip_js_comments(read_text(path))
        for usage in parse_admin_front_api_usages(path, text):
            usage.usage_status = classify_app_usage(usage)
            usage.confidence = "confirmed"
            usages_by_path.setdefault(usage.path, []).append(usage)
    return usages_by_path


def scan_tagby_frontend(root: Path | None = None) -> dict[str, list[AppUsage]]:
    root = root or TAGBY_FRONTEND_ROOT
    if not root or not root.exists():
        return {}

    usages_by_path: dict[str, list[AppUsage]] = {}
    source_files: list[Path] = []
    for suffix in (".ts", ".tsx", ".js", ".jsx", ".vue"):
        source_files.extend(iter_files(root / "apps", suffix))
        source_files.extend(iter_files(root / "packages/api/src", suffix))
    for path in sorted(set(source_files)):
        text = strip_js_comments(read_text(path))
        for usage in parse_tagby_frontend_api_usages(path, text, repo_name="tagby-frontend"):
            usage.usage_status = classify_app_usage(usage)
            usage.confidence = "confirmed"
            usages_by_path.setdefault(usage.path, []).append(usage)
    return usages_by_path


def scan_tagby_commerce(root: Path | None = None) -> dict[str, list[AppUsage]]:
    root = root or TAGBY_COMMERCE_ROOT
    if not root or not root.exists():
        return {}

    usages_by_path: dict[str, list[AppUsage]] = {}
    source_files: list[Path] = []
    for suffix in (".ts", ".tsx", ".js", ".jsx", ".vue"):
        source_files.extend(iter_files(root / "src", suffix))
    for path in sorted(set(source_files)):
        text = strip_js_comments(read_text(path))
        for usage in parse_tagby_frontend_api_usages(path, text, repo_name="tagby-commerce-2.0"):
            usage.usage_status = classify_app_usage(usage)
            usage.confidence = "confirmed"
            usages_by_path.setdefault(usage.path, []).append(usage)
    return usages_by_path


def strip_js_comments(text: str) -> str:
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.DOTALL)
    return re.sub(r"(^|[^:])//.*", r"\1", text)


def parse_tagby_frontend_api_usages(path: Path, text: str, repo_name: str = "tagby-frontend") -> list[AppUsage]:
    usages: list[AppUsage] = []
    usages.extend(parse_tagby_frontend_method_calls(path, text, repo_name))
    usages.extend(parse_tagby_frontend_callable_fetch_calls(path, text, repo_name))
    return sorted(
        dedupe_usages(usages),
        key=lambda usage: (usage.http_method or "", usage.path, usage.api_method or ""),
    )


def parse_tagby_frontend_method_calls(path: Path, text: str, repo_name: str = "tagby-frontend") -> list[AppUsage]:
    usages: list[AppUsage] = []
    method_pattern = re.compile(
        r"(?P<client>\b(?:this\.)?[A-Za-z_$][\w$]*)\s*\.\s*"
        r"(?P<method>get|post|put|patch|delete)\s*"
        r"(?:<[^;\n()]*>)?\s*\(\s*(?P<quote>[\"'`])"
        r"(?P<endpoint>(?:\\.|(?!\3).)*?)\3",
        re.DOTALL,
    )
    for match in method_pattern.finditer(text):
        endpoint = normalize_frontend_endpoint(match.group("endpoint"))
        if not endpoint:
            continue
        method_name = enclosing_js_function_name(text, match.start())
        client = match.group("client")
        usages.append(
            AppUsage(
                path_const=slugify_text(client + "-" + endpoint),
                path=endpoint,
                repo_name=repo_name,
                http_method=match.group("method").upper(),
                api_file=rel(path),
                api_class=client,
                api_method=method_name or match.group("method"),
                repository_methods=[method_name] if method_name else [],
                repository_callers=[caller_label(path, method_name)],
                business_callers=[],
                screen_candidates=tagby_frontend_screen_candidates(path),
                usage_status="used",
                confidence="confirmed",
            )
        )
    return usages


def parse_tagby_frontend_callable_fetch_calls(path: Path, text: str, repo_name: str = "tagby-frontend") -> list[AppUsage]:
    usages: list[AppUsage] = []
    callable_pattern = re.compile(
        r"\b(?P<client>[A-Za-z_$][\w$]*(?:API|Api|\$fetch))\s*"
        r"(?:<[^;\n()]*>)?\s*\(\s*(?P<quote>[\"'`])"
        r"(?P<endpoint>(?:\\.|(?!\2).)*?)\2",
        re.DOTALL,
    )
    for match in callable_pattern.finditer(text):
        endpoint = normalize_frontend_endpoint(match.group("endpoint"))
        if not endpoint:
            continue
        method_name = enclosing_js_function_name(text, match.start())
        usages.append(
            AppUsage(
                path_const=slugify_text(match.group("client") + "-" + endpoint),
                path=endpoint,
                repo_name=repo_name,
                http_method=infer_fetch_options_method(text, match.end()) or "GET",
                api_file=rel(path),
                api_class=match.group("client"),
                api_method=method_name or match.group("client"),
                repository_methods=[method_name] if method_name else [],
                repository_callers=[caller_label(path, method_name)],
                business_callers=[],
                screen_candidates=tagby_frontend_screen_candidates(path),
                usage_status="used",
                confidence="confirmed",
            )
        )
    return usages


def normalize_frontend_endpoint(endpoint: str) -> str | None:
    endpoint = endpoint.strip()
    if re.match(r"^https?://", endpoint):
        return None
    endpoint = re.sub(r"\$\{\s*process\.env\.[^}]+\}", "", endpoint)
    endpoint = re.sub(r"\$\{\s*import\.meta\.env\.[^}]+\}", "", endpoint)
    endpoint = re.sub(r"\$\{\s*useRuntimeConfig\(\)[^}]+\}", "", endpoint)
    endpoint = re.sub(r"\$\{\s*([A-Za-z_$][\w$]*)\s*\}", r"{\1}", endpoint)
    endpoint = re.sub(r"\$\{[^}]+\}", "{}", endpoint)
    endpoint = endpoint.split("?", 1)[0]
    if "://" in endpoint or not endpoint.startswith("/"):
        return None
    if endpoint.startswith(("/api/v1/", "/api/files/")):
        return None
    return normalize_path(normalize_path_placeholders(endpoint))


def normalize_path_placeholders(endpoint: str) -> str:
    def normalize_name(match: re.Match[str]) -> str:
        name = match.group(1)
        normalized = re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()
        return "{" + normalized + "}"

    return re.sub(r"\{([A-Za-z_$][\w$]*)\}", normalize_name, endpoint)


def infer_fetch_options_method(text: str, offset: int) -> str | None:
    fragment = text[offset : offset + 500]
    comma_index = fragment.find(",")
    close_index = fragment.find(")")
    if comma_index == -1 or (close_index != -1 and close_index < comma_index):
        return None
    match = re.search(r"\bmethod\s*:\s*[\"'](?P<method>GET|POST|PUT|PATCH|DELETE)[\"']", fragment[comma_index:])
    return match.group("method") if match else None


def tagby_frontend_screen_candidates(path: Path) -> list[str]:
    source = rel(path)
    return [source]


def parse_admin_front_api_usages(path: Path, text: str) -> list[AppUsage]:
    usages: list[AppUsage] = []
    usages.extend(parse_admin_front_http_calls(path, text))
    usages.extend(parse_admin_front_axios_frame_calls(path, text))
    return sorted(
        dedupe_usages(usages),
        key=lambda usage: (usage.http_method or "", usage.path, usage.api_method or ""),
    )


def parse_admin_front_http_calls(path: Path, text: str) -> list[AppUsage]:
    usages: list[AppUsage] = []
    call_pattern = re.compile(
        r"\b(?P<client>axios|syncApi|asyncApi|asyncV2Api)\s*\.\s*"
        r"(?P<method>get|post|put|patch|delete)\s*\(\s*(?P<quote>[\"'`])"
        r"(?P<endpoint>(?:\\.|(?!\3).)*?)\3",
        re.DOTALL,
    )
    for match in call_pattern.finditer(text):
        client = match.group("client")
        raw_endpoint = match.group("endpoint")
        endpoint = normalize_admin_front_endpoint(raw_endpoint)
        if client == "axios" and "process.env." not in raw_endpoint:
            continue
        if not endpoint:
            continue
        method_name = enclosing_js_function_name(text, match.start())
        usages.append(
            AppUsage(
                path_const=slugify_text(client + "-" + endpoint),
                path=endpoint,
                repo_name="tagby-admin-front",
                http_method=match.group("method").upper(),
                api_file=rel(path),
                api_class=client,
                api_method=method_name or match.group("method"),
                repository_methods=[method_name] if method_name else [],
                repository_callers=[caller_label(path, method_name)],
                business_callers=[],
                screen_candidates=admin_front_screen_candidates(path),
                usage_status="used",
                confidence="confirmed",
            )
        )
    return usages


def parse_admin_front_axios_frame_calls(path: Path, text: str) -> list[AppUsage]:
    usages: list[AppUsage] = []
    frame_pattern = re.compile(
        r"(?:(?P<property>[A-Za-z_$][\w$]*)\s*:\s*)?axiosFrame\(\s*"
        r"(?P<method_quote>[\"'])(?P<method>get|post|put|patch|delete)(?P=method_quote)\s*,\s*"
        r"(?P<endpoint_quote>[\"'])(?P<endpoint>[^\"']+)(?P=endpoint_quote)",
        re.IGNORECASE,
    )
    for match in frame_pattern.finditer(text):
        endpoint = normalize_admin_front_endpoint(match.group("endpoint"))
        if not endpoint:
            continue
        method_name = match.group("property") or enclosing_js_function_name(text, match.start()) or match.group("method")
        usages.append(
            AppUsage(
                path_const=slugify_text("axiosFrame-" + endpoint),
                path=endpoint,
                repo_name="tagby-admin-front",
                http_method=match.group("method").upper(),
                api_file=rel(path),
                api_class="axiosFrame",
                api_method=method_name,
                repository_methods=[method_name] if method_name else [],
                repository_callers=[caller_label(path, method_name)],
                business_callers=[],
                screen_candidates=admin_front_screen_candidates(path),
                usage_status="used",
                confidence="confirmed",
            )
        )
    return usages


def normalize_admin_front_endpoint(endpoint: str) -> str | None:
    endpoint = endpoint.strip()
    if re.match(r"^https?://", endpoint):
        return None
    endpoint = re.sub(r"\$\{\s*process\.env\.[^}]+\}", "", endpoint)
    endpoint = re.sub(r"\$\{\s*([A-Za-z_$][\w$]*)\s*\}", r"{\1}", endpoint)
    endpoint = re.sub(r"\$\{[^}]+\}", "{}", endpoint)
    endpoint = endpoint.split("?", 1)[0]
    if "://" in endpoint or not endpoint.startswith("/"):
        return None
    return normalize_path(endpoint)


def enclosing_js_function_name(text: str, offset: int) -> str | None:
    prefix = text[:offset]
    patterns = [
        r"(?:async\s+)?(?:function\s+)?([A-Za-z_$][\w$]*)\s*\([^)]*\)\s*\{[^{}]*$",
        r"(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*(?:async\s*)?\([^)]*\)\s*=>\s*\{?[^{}]*$",
        r"([A-Za-z_$][\w$]*)\s*\([^)]*\)\s*\{[^{}]*$",
        r"([A-Za-z_$][\w$]*)\s*:\s*(?:async\s*)?(?:function\s*)?\([^)]*\)\s*(?:=>)?\s*\{?[^{}]*$",
    ]
    for line in reversed(prefix.splitlines()[-80:]):
        stripped = line.strip()
        for pattern in patterns:
            match = re.search(pattern, stripped)
            if match and not is_js_control_keyword(match.group(1)):
                return match.group(1)
    return None


def is_js_control_keyword(name: str) -> bool:
    return name in {
        "if",
        "for",
        "while",
        "switch",
        "catch",
        "try",
        "else",
    }


def caller_label(path: Path, method_name: str | None) -> str:
    return f"{rel(path)}#{method_name}" if method_name else rel(path)


def admin_front_screen_candidates(path: Path) -> list[str]:
    path_text = rel(path)
    route_status, route_name = admin_front_route_status_for_file(path_text)
    if route_status and route_status != "unknown_non_view":
        return [f"{path_text} [route-audit: {route_status} via {route_name}]"]
    if "/views/" in path_text or path.suffix == ".vue":
        return [f"{path_text} [route-audit: unknown_route]"]
    return []


def load_admin_route_audit() -> dict[str, object]:
    global ADMIN_ROUTE_AUDIT_CACHE
    if ADMIN_ROUTE_AUDIT_CACHE is not None:
        return ADMIN_ROUTE_AUDIT_CACHE
    path = REPORTS_ROOT / "admin-front-route-reachability.json"
    if not path.exists():
        ADMIN_ROUTE_AUDIT_CACHE = {}
        return ADMIN_ROUTE_AUDIT_CACHE
    try:
        ADMIN_ROUTE_AUDIT_CACHE = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        ADMIN_ROUTE_AUDIT_CACHE = {}
    return ADMIN_ROUTE_AUDIT_CACHE


def admin_front_route_status_for_file(source_file: str | None) -> tuple[str | None, str | None]:
    if not source_file:
        return None, None
    source = source_file.split("#", 1)[0]
    if source.startswith("tagby-admin-front/"):
        source = source[len("tagby-admin-front/") :]
    if not source.startswith("src/"):
        return None, None
    audit = load_admin_route_audit()
    routes = audit.get("routes", []) if isinstance(audit, dict) else []
    best: tuple[int, str, str] | None = None
    for route in routes:
        if not isinstance(route, dict):
            continue
        component_file = route.get("component_file")
        status = route.get("status")
        name = route.get("name")
        if not isinstance(component_file, str) or not isinstance(status, str) or not isinstance(name, str):
            continue
        component_dir = str(Path(component_file).parent)
        component_depth = len(Path(component_dir).parts)
        component_name = Path(component_file).name
        can_match_directory = component_depth >= 5 or component_name in {"View.vue", "page.vue", "index.vue"}
        if source == component_file or (can_match_directory and source.startswith(component_dir.rstrip("/") + "/")):
            score = len(component_dir) + (10000 if source == component_file else 0)
            if best is None or score > best[0]:
                best = (score, status, name)
    if best:
        return best[1], best[2]
    if source.startswith("src/views/"):
        return "unknown_route", "not-mapped"
    return "unknown_non_view", "not-mapped"


def dedupe_usages(usages: list[AppUsage]) -> list[AppUsage]:
    seen: set[tuple[str, str, str, str]] = set()
    result: list[AppUsage] = []
    for usage in usages:
        key = (
            usage.repo_name,
            usage.http_method or "",
            normalize_match_key(usage.path),
            usage.repository_callers[0] if usage.repository_callers else usage.api_file or "",
        )
        if key in seen:
            continue
        seen.add(key)
        result.append(usage)
    return result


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

        names = extract_route_audit_names(line)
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


def extract_route_audit_names(line: str) -> set[str]:
    stripped = line.strip()
    if stripped.startswith("|") and not re.match(r"^\|\s*-+", stripped):
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if cells:
            return extract_screen_like_names(cells[0])
    return extract_screen_like_names(line)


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
            status = route_audit_status(class_name, route_audit)
            if status in {"actual", "hidden", "hold"}:
                results.add(screen_candidate_label(path, class_name, route_audit, status))

    for caller_path in symbol_files:
        for screen_path in companion_screen_files(caller_path, dart_files):
            text = strip_dart_comments(read_text(screen_path))
            for class_name in screen_like_classes(text):
                status = route_audit_status(class_name, route_audit)
                if status in {"actual", "hidden", "hold"}:
                    results.add(screen_candidate_label(screen_path, class_name, route_audit, status))

    return sorted(results)


def is_route_audit_actual(class_name: str, route_audit: RouteAudit) -> bool:
    return route_audit_status(class_name, route_audit) == "actual"


def route_audit_status(class_name: str, route_audit: RouteAudit) -> str:
    if not route_audit.file:
        return "static"
    route_name = class_name.replace("Screen", "Route")
    if class_name in route_audit.hidden_names:
        return "hidden"
    if route_name in route_audit.hidden_names:
        return "hidden"
    if class_name in route_audit.hold_names or route_name in route_audit.hold_names:
        return "hold"
    if class_name in route_audit.actual_names:
        return "actual"
    if route_name in route_audit.actual_names:
        return "actual"
    return "unknown"


def screen_candidate_label(path: Path, class_name: str, route_audit: RouteAudit, status: str = "static") -> str:
    if route_audit.file:
        if status == "hidden":
            suffix = "route-audit: app_dead_screen_candidate"
        elif status == "hold":
            suffix = "route-audit: app_hold_screen_candidate"
        elif status == "actual":
            suffix = "route-audit: app_live_entrypoint"
        else:
            suffix = f"route-audit: app_{status}"
    else:
        suffix = "static"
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
    return scan_fastapi_provider(root, root / "application/api/src/endpoint", "tagby-backend")


def scan_tagby_async(root: Path | None = None) -> dict[str, list[Provider]]:
    root = root or TAGBY_ASYNC_ROOT
    if not root or not root.exists():
        return {}
    return scan_fastapi_provider(root, root / "src/endpoint", "tagby-async-2.0")


def scan_fastapi_provider(root: Path, endpoint_root: Path, system: str) -> dict[str, list[Provider]]:
    providers: dict[str, list[Provider]] = {}
    if not endpoint_root.exists():
        return providers
    inherited_prefixes = backend_inherited_router_prefixes(endpoint_root)
    for path in iter_files(endpoint_root, ".py"):
        text = read_text(path)
        router_prefixes = backend_router_prefixes(text)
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
                    system=system,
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
    for match in re.finditer(r"(\w+)\s*=\s*(?:APIRouter|(?:API|Tagby)Router)\((?P<args>.*?)\)", text, re.DOTALL):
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
    admin_front_usages = scan_admin_front()
    for usage_path, usage_list in admin_front_usages.items():
        app_usages.setdefault(usage_path, []).extend(usage_list)
    tagby_frontend_usages = scan_tagby_frontend()
    for usage_path, usage_list in tagby_frontend_usages.items():
        app_usages.setdefault(usage_path, []).extend(usage_list)
    tagby_commerce_usages = scan_tagby_commerce()
    for usage_path, usage_list in tagby_commerce_usages.items():
        app_usages.setdefault(usage_path, []).extend(usage_list)
    legacy = scan_legacy()
    backend = scan_backend()
    tagby_async = scan_tagby_async()
    other_provider_sets = [tagby_async]
    other_provider_paths = set().union(*(set(providers) for providers in other_provider_sets)) if other_provider_sets else set()
    paths = canonical_paths(set(TARGET_PATHS) | set(app_usages) | set(legacy) | set(backend) | other_provider_paths)
    if scope == "target":
        target_keys = {normalize_no_slash(path) for path in TARGET_PATHS}
        paths = [path for path in paths if normalize_no_slash(path) in target_keys]
    nodes: list[ApiNode] = []
    for path in sorted(paths):
        app_for_path = matching_app_usages(path, app_usages)
        app_method = next((usage.http_method for usage in app_for_path if usage.http_method), None)
        legacy_for_path = matching_providers(path, legacy, app_method)
        backend_for_path = matching_providers(path, backend, app_method)
        other_for_path = [
            provider
            for provider_set in other_provider_sets
            for provider in matching_providers(path, provider_set, app_method)
        ]
        method = infer_primary_method(path, app_for_path, legacy_for_path, backend_for_path, other_for_path)
        node = ApiNode(
            path=path,
            http_method=method,
            app_usages=app_for_path,
            legacy_providers=legacy_for_path,
            backend_providers=backend_for_path,
            other_providers=other_for_path,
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
            if all_providers(node)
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


def all_providers(node: ApiNode) -> list[Provider]:
    return node.backend_providers + node.legacy_providers + node.other_providers


def other_providers_by_system(node: ApiNode) -> dict[str, list[Provider]]:
    grouped: dict[str, list[Provider]] = {}
    for provider in node.other_providers:
        grouped.setdefault(provider.system, []).append(provider)
    return dict(sorted(grouped.items()))


def infer_primary_method(
    path: str,
    app: list[AppUsage],
    legacy: list[Provider],
    backend: list[Provider],
    other: list[Provider] | None = None,
) -> str:
    for usage in app:
        if usage.http_method:
            return usage.http_method
    for provider in backend + legacy + (other or []):
        if provider.http_methods:
            return provider.http_methods[0]
    return "ANY"


def classify_provider_status(node: ApiNode) -> str:
    has_app = bool(node.app_usages)
    has_legacy = bool(node.legacy_providers)
    has_backend = bool(node.backend_providers)
    has_other = bool(node.other_providers)
    if has_legacy and has_backend:
        return "multi-provider" if has_other else "both"
    if has_other and (has_legacy or has_backend):
        return "multi-provider"
    if has_legacy:
        return "legacy-only"
    if has_backend:
        return "backend-only"
    if has_other:
        systems = sorted({provider.system for provider in node.other_providers})
        return ",".join(systems) + "-only"
    if has_app:
        return "app-only"
    return "unknown"


def classify_migration_status(node: ApiNode) -> str:
    if node.provider_status == "both":
        return "mapped"
    if node.provider_status == "multi-provider":
        return "mapped"
    if node.provider_status == "backend-only":
        return "migrated"
    if node.provider_status == "legacy-only":
        return "not-started"
    if node.provider_status == "app-only":
        return "missing-provider"
    if node.other_providers:
        return "not-applicable"
    return "not-started"


def classify_node_usage(node: ApiNode) -> str:
    statuses = {usage.usage_status for usage in node.app_usages}
    if "used" in statuses:
        return "used"
    if "declared-only" in statuses:
        return "declared-only"
    if all_providers(node):
        return "provider-only"
    return "unknown"


def classify_node_confidence(node: ApiNode) -> str:
    if node.app_usages and all_providers(node):
        return "confirmed"
    if node.app_usages or all_providers(node):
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
    if node.usage_status == "used" and all_providers(node):
        return "active-provider"
    if node.usage_status == "provider-only":
        return "provider-only"
    return node.usage_status


def cleanup_status_for_node(node: ApiNode) -> str:
    if node.usage_status == "declared-only":
        return "cleanup-review"
    if node.usage_status == "provider-only":
        return "cleanup-review"
    return "not-a-cleanup-candidate"


def client_removal_review_label(node: ApiNode) -> str:
    if not node.app_usages:
        return "not-discovered"
    reviews: set[str] = set()
    for usage in node.app_usages:
        statuses = client_entrypoint_statuses_for_usage(usage)
        if not statuses:
            reviews.add("unknown_entrypoint")
            continue
        reviews.update(removal_review_status(status) for status, _ in statuses)
    if "needs_removal_review" in reviews:
        if reviews <= {"needs_removal_review"}:
            return "needs_removal_review"
        return "mixed_needs_removal_review"
    if "hold" in reviews:
        return "hold"
    if "unknown_entrypoint" in reviews:
        return "unknown_entrypoint"
    return "live_or_referenced"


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
    if docs_root is None:
        docs_root = USED_BY_APP_DOCS_ROOT if usage.repo_name == "tagby-app-2.0" else DOCS_ROOT / "used-by" / usage.repo_name
    return docs_root / f"USED BY - {usage.repo_name} - {filename_safe(used_by_display_name(usage))}.md"


def provider_node_path(provider: Provider) -> Path:
    if provider.system == "tagby-backend":
        return PROVIDED_BY_BACKEND_DOCS_ROOT / f"PROVIDED BY - tagby-backend - {filename_safe(provider_display_name(provider))}.md"
    if provider.system == "tagby-api-2.0":
        return PROVIDED_BY_LEGACY_DOCS_ROOT / f"PROVIDED BY - tagby-api-2.0 - {filename_safe(provider_display_name(provider))}.md"
    return DOCS_ROOT / "provided-by" / provider.system / f"PROVIDED BY - {provider.system} - {filename_safe(provider_display_name(provider))}.md"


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
    human_notes = "" if is_default_human_notes(human_notes) else (human_notes or "")
    human_notes_block = f"\n\n{human_notes}" if human_notes else ""
    title = f"# [API] {api_endpoint_label(node)}"
    return f"""{title}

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
<!-- AUTO:RELATED_APIS_END -->{human_notes_block}
"""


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
    repos = {usage.repo_name for usage in node.app_usages}
    repos.update(provider.system for provider in all_providers(node))
    return sorted(repos)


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
            f"| Client removal review | `{client_removal_review_label(node)}` |",
            f"| Confidence | `{node.confidence}` |",
        ]
    )


def render_compact_app_usage(node: ApiNode) -> str:
    if not node.app_usages:
        return "- client repo: not discovered"
    lines: list[str] = []
    for usage in node.app_usages:
        lines.extend(
            [
                f"### {usage.repo_name}",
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
    for system, providers in other_providers_by_system(node).items():
        lines.extend(["", f"### {system}"])
        lines.extend(format_compact_provider_lines(providers))
    return "\n".join(lines)


def render_compact_change_impact(node: ApiNode) -> str:
    app_screens = sorted({p for usage in node.app_usages for p in usage.screen_candidates})
    app_logic = sorted({p for usage in node.app_usages for p in usage.repository_callers + usage.business_callers})
    backend_paths = sorted({provider.file for provider in node.backend_providers})
    legacy_paths = sorted({provider.file for provider in node.legacy_providers})
    other_paths = sorted({provider.file for provider in node.other_providers})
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
            "### Other provider impact",
            format_paths_bullets(other_paths),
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


def extract_human_notes(existing: str) -> str | None:
    match = re.search(r"(^## Human Notes\s*\n.*?)(?=^## |\Z)", existing, flags=re.DOTALL | re.MULTILINE)
    if not match:
        return None
    return match.group(1).rstrip()


def is_default_human_notes(human_notes: str | None) -> bool:
    if not human_notes:
        return False
    normalized = "\n".join(line.strip() for line in human_notes.strip().splitlines() if line.strip())
    required = [
        "## Human Notes",
        "- Purpose: TODO",
        "- Policy: TODO",
        "- Migration decision: TODO",
        "- Delete decision: TODO",
    ]
    return all(item in normalized for item in required)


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
    used_by_links = ", ".join(wiki_link(used_by_node_path(usage), usage.repo_name + " - " + used_by_display_name(usage)) for usage in node.app_usages)
    backend_links = ", ".join(wiki_link(provider_node_path(provider), provider_display_name(provider)) for provider in node.backend_providers)
    legacy_links = ", ".join(wiki_link(provider_node_path(provider), provider_display_name(provider)) for provider in node.legacy_providers)
    other_links = ", ".join(wiki_link(provider_node_path(provider), provider.system + " - " + provider_display_name(provider)) for provider in node.other_providers)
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
            f"| Provided by other repos | {other_links or '`not discovered`'} |",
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
        return "- client repo: not discovered"
    lines = []
    for usage in node.app_usages:
        lines.extend(
            [
                f"### {wiki_link(used_by_node_path(usage), '[USED BY] ' + usage.repo_name + ' - ' + used_by_display_name(usage))}",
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
    for system, providers in other_providers_by_system(node).items():
        lines.extend(["", f"### {system}"])
        lines.extend(format_provider_lines(providers))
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
    other_paths = sorted({provider.file for provider in node.other_providers})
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
            "",
            "### Other provider impact",
            format_paths_bullets(other_paths),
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
    return f"""# [USED BY:{usage.repo_name}] {display_name}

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
    for node in nodes:
        for provider in all_providers(node):
            provider_node_path(provider).parent.mkdir(parents=True, exist_ok=True)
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
            f"# [REPO] {repo}",
            "",
            "Generated connector node for Obsidian Graph view.",
            "",
            "Use backlinks to inspect API nodes used or provided by this repo.",
            "",
        ]
    )


def render_domain_hub(domain: str, generated_at: str) -> str:
    return "\n".join(
        [
            f"# [DOMAIN] {domain}",
            "",
            "Generated connector node for Obsidian Graph view.",
            "",
            "Use backlinks to inspect API nodes in this endpoint domain.",
            "",
        ]
    )


def write_related_nodes(node: ApiNode, generated_at: str) -> list[Path]:
    written: list[Path] = []
    for usage in node.app_usages:
        path = used_by_node_path(usage)
        path.parent.mkdir(parents=True, exist_ok=True)
        content = render_app_usage_detail(usage, node, generated_at)
        if path.exists():
            content = update_existing_detail(read_text(path), content)
        path.write_text(content, encoding="utf-8")
        written.append(path)
    for provider in all_providers(node):
        path = provider_node_path(provider)
        path.parent.mkdir(parents=True, exist_ok=True)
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
        write_admin_front_route_api_report(nodes, reports_root, link_nodes),
        write_client_entrypoint_api_report(nodes, reports_root, link_nodes),
        write_app_provider_missing_report(nodes, reports_root, link_nodes),
        write_cleanup_report(nodes, reports_root, link_nodes),
        write_migration_report(nodes, reports_root, link_nodes),
        write_deprecated_report(nodes, reports_root, link_nodes),
        write_tagby_api_only_report(nodes, reports_root, link_nodes),
        write_tagby_api_provider_only_report(nodes, reports_root, link_nodes),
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


def write_admin_front_route_api_report(nodes: list[ApiNode], reports_root: Path, link_nodes: bool = True) -> Path:
    path = reports_root / "admin-front-route-api-review.md"
    admin_rows: list[tuple[str, ApiNode, AppUsage, str, str]] = []
    for node in nodes:
        for usage in node.app_usages:
            if usage.repo_name != "tagby-admin-front":
                continue
            route_status, route_name = admin_front_route_status_for_file(usage.api_file)
            admin_rows.append(
                (
                    route_status or "unknown",
                    node,
                    usage,
                    route_name or "not-mapped",
                    usage.api_file or "not-found",
                )
            )

    lines = [
        "# Admin Front Route API Review",
        "",
        "Generated by api_graph_harness. Use `Route status` to filter APIs used by admin-front dead-route candidates.",
        "",
        "Route status comes from `reports/admin-front-route-reachability.json`.",
        "",
        "## URL Only Candidate Dead API Usage",
        "",
        "| API | Route status | Route | Admin call | Source | Provided by | Current state |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    dead_rows = [row for row in admin_rows if row[0] == "url_only_candidate_dead"]
    for status, node, usage, route_name, source in sorted(dead_rows, key=admin_route_api_sort_key):
        lines.append(admin_route_api_row(node, usage, status, route_name, source, link_nodes))
    if not dead_rows:
        lines.append("| `none` | `none` | `none` | `none` | `none` | `none` | `none` |")

    lines.extend(
        [
            "",
            "## APIs Only Seen In Dead Admin Routes",
            "",
            "These APIs have admin-front usage, and every mapped admin-front usage is `url_only_candidate_dead`. Check other clients/providers before deleting.",
            "",
            "| API | Dead admin routes | Admin calls | Provided by | Current state |",
            "| --- | --- | --- | --- | --- |",
        ]
    )
    only_dead_rows = admin_only_dead_route_api_rows(nodes)
    for node, routes, calls in only_dead_rows:
        lines.append(
            f"| {report_api_label(node, link_nodes)} "
            f"| {format_inline_list(routes)} "
            f"| {format_inline_list(calls)} "
            f"| `{provider_systems_label(node)}` "
            f"| `{api_current_state(node)}` |"
        )
    if not only_dead_rows:
        lines.append("| `none` | `none` | `none` | `none` | `none` |")

    lines.extend(
        [
            "",
            "## All Admin API Usage By Route Status",
            "",
            "| API | Route status | Route | Admin call | Source | Provided by | Current state |",
            "| --- | --- | --- | --- | --- | --- | --- |",
        ]
    )
    for status, node, usage, route_name, source in sorted(admin_rows, key=admin_route_api_sort_key):
        lines.append(admin_route_api_row(node, usage, status, route_name, source, link_nodes))
    if not admin_rows:
        lines.append("| `none` | `none` | `none` | `none` | `none` | `none` | `none` |")

    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def write_client_entrypoint_api_report(nodes: list[ApiNode], reports_root: Path, link_nodes: bool = True) -> Path:
    path = reports_root / "client-entrypoint-api-review.md"
    rows: list[tuple[str, str, ApiNode, AppUsage, str, str]] = []
    for node in nodes:
        for usage in node.app_usages:
            statuses = client_entrypoint_statuses_for_usage(usage)
            if not statuses:
                statuses = [("unknown_entrypoint", "not-mapped")]
            for status, entrypoint in statuses:
                review = removal_review_status(status)
                rows.append((review, status, node, usage, entrypoint, usage.api_file or "not-found"))

    lines = [
        "# Client Entrypoint API Review",
        "",
        "Generated by api_graph_harness. Filter `Removal review` to find APIs attached to unreachable client entrypoints.",
        "",
        "| API | Client | Removal review | Entrypoint status | Entrypoint | Client call | Source | Provided by | Current state |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for review, status, node, usage, entrypoint, source in sorted(rows, key=client_entrypoint_api_sort_key):
        lines.append(client_entrypoint_api_row(node, usage, review, status, entrypoint, source, link_nodes))
    if not rows:
        lines.append("| `none` | `none` | `none` | `none` | `none` | `none` | `none` | `none` | `none` |")

    lines.extend(
        [
            "",
            "## APIs Only Seen In Dead Client Entrypoints",
            "",
            "These APIs have client usage, and every mapped client entrypoint is a dead/unreachable candidate. Confirm external/deeplink/server-driven usage before deleting.",
            "",
            "| API | Clients | Dead entrypoints | Client calls | Provided by | Current state |",
            "| --- | --- | --- | --- | --- | --- |",
        ]
    )
    dead_only_rows = client_only_dead_entrypoint_api_rows(nodes)
    for node, clients, entrypoints, calls in dead_only_rows:
        lines.append(
            f"| {report_api_label(node, link_nodes)} "
            f"| {format_inline_list(clients)} "
            f"| {format_inline_list(entrypoints)} "
            f"| {format_inline_list(calls)} "
            f"| `{provider_systems_label(node)}` "
            f"| `{api_current_state(node)}` |"
        )
    if not dead_only_rows:
        lines.append("| `none` | `none` | `none` | `none` | `none` | `none` |")

    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def client_entrypoint_statuses_for_usage(usage: AppUsage) -> list[tuple[str, str]]:
    if usage.repo_name == "tagby-admin-front":
        status, route_name = admin_front_route_status_for_file(usage.api_file)
        return [(status or "unknown_entrypoint", route_name or "not-mapped")]
    statuses: list[tuple[str, str]] = []
    for candidate in usage.screen_candidates:
        match = re.search(r"\[route-audit:\s*([^\]]+)\]", candidate)
        if not match:
            continue
        status_text = match.group(1).strip()
        status = status_text.split(" via ", 1)[0]
        entrypoint = candidate.split(" [route-audit:", 1)[0]
        statuses.append((status, entrypoint))
    return sorted(set(statuses))


def removal_review_status(entrypoint_status: str) -> str:
    if entrypoint_status in {"url_only_candidate_dead", "app_dead_screen_candidate"}:
        return "needs_removal_review"
    if entrypoint_status in {"unknown_route", "unknown_non_view", "unknown_entrypoint"}:
        return "unknown_entrypoint"
    if entrypoint_status in {"app_hold_screen_candidate"}:
        return "hold"
    return "live_or_referenced"


def client_entrypoint_api_sort_key(row: tuple[str, str, ApiNode, AppUsage, str, str]) -> tuple[int, str, str, str]:
    review, status, node, usage, entrypoint, _ = row
    priority = {
        "needs_removal_review": 0,
        "hold": 1,
        "unknown_entrypoint": 2,
        "live_or_referenced": 3,
    }
    return (priority.get(review, 9), usage.repo_name, status, entrypoint + node.key)


def client_entrypoint_api_row(
    node: ApiNode,
    usage: AppUsage,
    review: str,
    status: str,
    entrypoint: str,
    source: str,
    link_nodes: bool = True,
) -> str:
    client = f"{usage.http_method or 'unknown'} {usage.api_class or 'unknown'}.{usage.api_method or 'not-found'}"
    return (
        f"| {report_api_label(node, link_nodes)} "
        f"| `{usage.repo_name}` "
        f"| `{review}` "
        f"| `{status}` "
        f"| `{entrypoint}` "
        f"| `{client}` "
        f"| `{source}` "
        f"| `{provider_systems_label(node)}` "
        f"| `{api_current_state(node)}` |"
    )


def client_only_dead_entrypoint_api_rows(nodes: list[ApiNode]) -> list[tuple[ApiNode, list[str], list[str], list[str]]]:
    rows: list[tuple[ApiNode, list[str], list[str], list[str]]] = []
    for node in nodes:
        statuses: list[str] = []
        clients: set[str] = set()
        entrypoints: set[str] = set()
        calls: set[str] = set()
        for usage in node.app_usages:
            usage_statuses = client_entrypoint_statuses_for_usage(usage)
            if not usage_statuses:
                statuses.append("unknown_entrypoint")
                continue
            for status, entrypoint in usage_statuses:
                statuses.append(status)
                clients.add(usage.repo_name)
                entrypoints.add(entrypoint)
                calls.add(f"{usage.repo_name}: {usage.http_method or 'unknown'} {usage.api_class or 'unknown'}.{usage.api_method or 'not-found'}")
        if statuses and all(removal_review_status(status) == "needs_removal_review" for status in statuses):
            rows.append((node, sorted(clients), sorted(entrypoints), sorted(calls)))
    return sorted(rows, key=lambda row: row[0].key)


def admin_only_dead_route_api_rows(nodes: list[ApiNode]) -> list[tuple[ApiNode, list[str], list[str]]]:
    rows: list[tuple[ApiNode, list[str], list[str]]] = []
    for node in nodes:
        admin_usages = [usage for usage in node.app_usages if usage.repo_name == "tagby-admin-front"]
        if not admin_usages:
            continue
        statuses: list[str] = []
        route_names: set[str] = set()
        calls: set[str] = set()
        for usage in admin_usages:
            status, route_name = admin_front_route_status_for_file(usage.api_file)
            statuses.append(status or "unknown")
            if route_name and route_name != "not-mapped":
                route_names.add(route_name)
            calls.add(f"{usage.http_method or 'unknown'} {usage.api_class or 'unknown'}.{usage.api_method or 'not-found'}")
        if statuses and all(status == "url_only_candidate_dead" for status in statuses):
            rows.append((node, sorted(route_names), sorted(calls)))
    return sorted(rows, key=lambda row: row[0].key)


def admin_route_api_sort_key(row: tuple[str, ApiNode, AppUsage, str, str]) -> tuple[int, str, str]:
    status, node, usage, route_name, _ = row
    priority = {
        "url_only_candidate_dead": 0,
        "unknown_route": 1,
        "unknown_non_view": 2,
        "live_depth": 3,
        "live_direct": 4,
    }
    return (priority.get(status, 9), route_name, node.key + (usage.api_method or ""))


def admin_route_api_row(
    node: ApiNode,
    usage: AppUsage,
    status: str,
    route_name: str,
    source: str,
    link_nodes: bool = True,
) -> str:
    client = f"{usage.http_method or 'unknown'} {usage.api_class or 'unknown'}.{usage.api_method or 'not-found'}"
    return (
        f"| {report_api_label(node, link_nodes)} "
        f"| `{status}` "
        f"| `{route_name}` "
        f"| `{client}` "
        f"| `{source}` "
        f"| `{provider_systems_label(node)}` "
        f"| `{api_current_state(node)}` |"
    )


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
                f"| Trace `{node.path}` in provider repos; then mark as scanner miss, external, or cleanup. |"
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
    repos = sorted({usage.repo_name for usage in node.app_usages})
    return ", ".join(repos) or "not discovered"


def provider_systems_label(node: ApiNode) -> str:
    providers = sorted({provider.system for provider in all_providers(node)})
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


def write_tagby_api_only_report(nodes: list[ApiNode], reports_root: Path, link_nodes: bool = True) -> Path:
    path = reports_root / "tagby-api-only-review.md"

    legacy_only = [node for node in nodes if provider_repo_set(node) == {"tagby-api-2.0"}]
    legacy_only_client_used = [node for node in legacy_only if node.app_usages]
    legacy_only_provider_only = [node for node in legacy_only if not node.app_usages]
    legacy_backend_overlap = [
        node
        for node in nodes
        if {"tagby-api-2.0", "tagby-backend"}.issubset(provider_repo_set(node))
    ]

    lines = [
        "# tagby-api-2.0 Only Review",
        "",
        "Generated by api_graph_harness. Use this to separate migration candidates from legacy cleanup candidates.",
        "",
        "## Summary",
        "",
        "| Bucket | Count | Meaning |",
        "| --- | --- | --- |",
        f"| `client-used tagby-api-2.0 only` | `{len(legacy_only_client_used)}` | Client still calls an API whose only discovered provider is tagby-api-2.0. Migrate or intentionally keep legacy. |",
        f"| `provider-only tagby-api-2.0 only` | `{len(legacy_only_provider_only)}` | Provider exists in tagby-api-2.0, but no configured client usage was discovered. Confirm before deleting. |",
        f"| `tagby-api-2.0 + tagby-backend overlap` | `{len(legacy_backend_overlap)}` | Both providers expose the path. Delete legacy only after traffic/client routing and response compatibility are confirmed. |",
        "",
        "## Client-Used tagby-api-2.0 Only",
        "",
        "| API | Used by | Usage status | Client removal review | Current state | Next action |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for node in sorted(legacy_only_client_used, key=lambda item: item.key):
        lines.append(
            f"| {report_api_label(node, link_nodes)} "
            f"| `{used_by_systems_label(node)}` "
            f"| `{node.usage_status}` "
            f"| `{client_removal_review_label(node)}` "
            f"| `{api_current_state(node)}` "
            f"| Migrate to tagby-backend/target provider, or mark as intentionally legacy. |"
        )
    if not legacy_only_client_used:
        lines.append("| `none` | `none` | `none` | `none` | `none` | No client-used legacy-only API discovered. |")

    lines.extend(
        [
            "",
            "## Provider-Only tagby-api-2.0 Only",
            "",
            "| API | Current state | Next action |",
            "| --- | --- | --- |",
        ]
    )
    for node in sorted(legacy_only_provider_only, key=lambda item: item.key):
        lines.append(
            f"| {report_api_label(node, link_nodes)} "
            f"| `{api_current_state(node)}` "
            f"| Confirm no unscanned client/server/external route uses it before deleting. |"
        )
    if not legacy_only_provider_only:
        lines.append("| `none` | `none` | No provider-only legacy API discovered. |")

    lines.extend(
        [
            "",
            "## tagby-api-2.0 and tagby-backend Overlap",
            "",
            "| API | Used by | Provided by | Current state | Next action |",
            "| --- | --- | --- | --- | --- |",
        ]
    )
    for node in sorted(legacy_backend_overlap, key=lambda item: item.key):
        lines.append(
            f"| {report_api_label(node, link_nodes)} "
            f"| `{used_by_systems_label(node)}` "
            f"| `{provider_systems_label(node)}` "
            f"| `{api_current_state(node)}` "
            f"| Legacy removal candidate only after routing and response compatibility are confirmed. |"
        )
    if not legacy_backend_overlap:
        lines.append("| `none` | `none` | `none` | `none` | No overlap discovered. |")

    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def write_tagby_api_provider_only_report(nodes: list[ApiNode], reports_root: Path, link_nodes: bool = True) -> Path:
    path = reports_root / "tagby-api-provider-only-review.md"
    rows = [
        node
        for node in nodes
        if provider_repo_set(node) == {"tagby-api-2.0"} and not node.app_usages
    ]
    domain_counts: dict[str, int] = {}
    for node in rows:
        domain_counts[api_domain(node)] = domain_counts.get(api_domain(node), 0) + 1

    lines = [
        "# tagby-api-2.0 Provider-Only Review",
        "",
        "Generated by api_graph_harness. These APIs have a tagby-api-2.0 provider, but no configured client usage was discovered.",
        "",
        "Use this as a cleanup/misscan review list, not as an automatic delete list. Check external callers, server-to-server calls, cron/webhook flows, and unscanned clients before removal.",
        "",
        "## Summary",
        "",
        "| Field | Value |",
        "| --- | --- |",
        f"| Provider-only tagby-api-2.0 APIs | `{len(rows)}` |",
        f"| Scope | `{reports_root.name}` |",
        "",
        "## Domain Counts",
        "",
        "| Domain | Count |",
        "| --- | --- |",
    ]
    for domain, count in sorted(domain_counts.items(), key=lambda item: (-item[1], item[0])):
        lines.append(f"| `{domain}` | `{count}` |")
    if not domain_counts:
        lines.append("| `none` | `0` |")

    lines.extend(
        [
            "",
            "## APIs",
            "",
            "| API | Provider handler | Source | Current state | Review action |",
            "| --- | --- | --- | --- | --- |",
        ]
    )
    for node in sorted(rows, key=lambda item: item.key):
        providers = node.legacy_providers
        handlers = sorted({provider.symbol for provider in providers})
        sources = sorted({provider.file for provider in providers})
        lines.append(
            f"| {report_api_label(node, link_nodes)} "
            f"| {format_inline_list(handlers)} "
            f"| {format_inline_list(sources)} "
            f"| `{api_current_state(node)}` "
            f"| Confirm no external/server/internal caller exists before deleting. |"
        )
    if not rows:
        lines.append("| `none` | `none` | `none` | `none` | No provider-only tagby-api-2.0 API discovered. |")

    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def provider_repo_set(node: ApiNode) -> set[str]:
    return {provider.system for provider in all_providers(node)}


def write_provider_inventory_report(nodes: list[ApiNode], reports_root: Path) -> Path:
    path = reports_root / "provider-inventory.md"
    lines = [
        "# Provider Inventory",
        "",
        "Generated by api_graph_harness. Provider routes discovered in configured provider repositories.",
        "",
        "| Provider | Method | Path | Handler | File | Used by client? |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for node in nodes:
        for provider in all_providers(node):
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
        paths.extend(provider_node_path(provider) for provider in all_providers(node))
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
    missing_full = missing_graph_paths(nodes, docs_root, node_mode="full")
    missing_compact = missing_graph_paths(nodes, docs_root, node_mode="compact")
    if not missing_full or not missing_compact:
        return {
            "status": "ready",
            "requires_human": False,
            "message": "Obsidian API node exists. Read it before changing related code.",
            "nodes": [node_to_dict(node) for node in nodes],
        }
    missing = missing_compact if len(missing_compact) <= len(missing_full) else missing_full
    if missing:
        return {
            "status": "missing-node",
            "requires_human": True,
            "message": "Code-backed API candidate exists, but one or more Obsidian graph nodes are missing. Ask for approval before writing.",
            "nodes": [node_to_dict(node) for node in nodes],
            "missing_paths": [str(path) for path in missing],
            "write_command": "python3 tools/api_graph_harness/api_graph_harness.py write --api <path> --approved-by <name>",
        }
    raise AssertionError("unreachable preflight state")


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
        "other_providers": [provider.__dict__ for provider in node.other_providers],
        "migration_links": [link.__dict__ for link in node.migration_links],
    }


if __name__ == "__main__":
    raise SystemExit(main())
