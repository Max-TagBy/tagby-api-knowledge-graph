import tempfile
import unittest
import json
from pathlib import Path

import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import api_graph_harness as harness


class ApiGraphHarnessTest(unittest.TestCase):
    def test_load_graph_config_resolves_paths_relative_to_config_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            config_path = root / "api_graph_config.json"
            config_path.write_text(
                json.dumps(
                    {
                        "workspace_root": "../workspace",
                        "docs_root": "api-knowledge-graph",
                        "repos": {
                            "tagby-app-2.0": "../workspace/tagby-app-2.0",
                            "tagby-api-2.0": "../workspace/tagby-api-2.0",
                            "tagby-backend": "../workspace/tagby-backend",
                        },
                    }
                ),
                encoding="utf-8",
            )

            config = harness.load_graph_config(config_path)

            self.assertEqual((root / "../workspace").resolve(), config.root)
            self.assertEqual((root / "api-knowledge-graph").resolve(), config.docs_root)
            self.assertEqual((root / "../workspace/tagby-app-2.0").resolve(), config.app_root)
            self.assertEqual((root / "../workspace/tagby-api-2.0").resolve(), config.legacy_root)
            self.assertEqual((root / "../workspace/tagby-backend").resolve(), config.backend_root)

    def test_missing_nodes_are_detected(self):
        node = harness.ApiNode(path="/campaign/mission/detail/inf", http_method="GET")
        with tempfile.TemporaryDirectory() as tmp:
            missing = harness.missing_nodes([node], Path(tmp))
        self.assertEqual([node], missing)

    def test_write_requires_approval(self):
        node = harness.ApiNode(path="/campaign/mission/detail/inf", http_method="GET")
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(PermissionError):
                harness.write_nodes([node], approved_by=None, docs_root=Path(tmp))

    def test_write_creates_node_after_approval(self):
        node = harness.ApiNode(path="/campaign/mission/detail/inf", http_method="GET")
        with tempfile.TemporaryDirectory() as tmp:
            written = harness.write_nodes([node], approved_by="test", docs_root=Path(tmp))
            self.assertEqual(1, len(written))
            self.assertTrue(written[0].exists())
            content = written[0].read_text(encoding="utf-8")
            self.assertEqual("API - GET campaign mission detail inf.md", written[0].name)
            self.assertIn("# [API] GET /campaign/mission/detail/inf", content)
            self.assertIn("| Path | `/campaign/mission/detail/inf` |", content)
            self.assertIn("<!-- AUTO:USED_BY_START -->", content)

    def test_write_creates_related_nodes_and_api_links(self):
        usage = harness.AppUsage(
            path_const="campaignMissionDetailInf",
            path="/campaign/mission/detail/inf",
            http_method="GET",
            api_file="tagby-app-2.0/lib/data/network/api/campaign_mission_management_api.dart",
            api_method="getCampaignPostingManagement",
            usage_status="used",
            confidence="confirmed",
        )
        provider = harness.Provider(
            system="tagby-backend",
            path="/campaign/mission/detail/inf",
            http_methods=["GET"],
            file="tagby-backend/application/api/src/endpoint/campaign/mission.py",
            symbol="get_mission_detail_for_inf",
            confidence="confirmed",
        )
        node = harness.ApiNode(
            path="/campaign/mission/detail/inf",
            http_method="GET",
            app_usages=[usage],
            backend_providers=[provider],
        )
        with tempfile.TemporaryDirectory() as tmp:
            old_used_by_root = harness.USED_BY_APP_DOCS_ROOT
            old_backend_root = harness.PROVIDED_BY_BACKEND_DOCS_ROOT
            old_legacy_root = harness.PROVIDED_BY_LEGACY_DOCS_ROOT
            try:
                harness.USED_BY_APP_DOCS_ROOT = Path(tmp) / "used-by" / "tagby-app-2.0"
                harness.PROVIDED_BY_BACKEND_DOCS_ROOT = Path(tmp) / "provided-by" / "tagby-backend"
                harness.PROVIDED_BY_LEGACY_DOCS_ROOT = Path(tmp) / "provided-by" / "tagby-api-2.0"
                written = harness.write_nodes([node], approved_by="test", docs_root=Path(tmp) / "apis")
                api_content = (Path(tmp) / "apis" / "API - GET campaign mission detail inf.md").read_text(encoding="utf-8")
                self.assertGreaterEqual(len(written), 3)
                self.assertIn("[[", api_content)
                self.assertNotIn("[[api-knowledge-graph/", api_content)
                self.assertIn(
                    "[[",
                    (
                        Path(tmp)
                        / "used-by"
                        / "tagby-app-2.0"
                        / "USED BY - tagby-app-2.0 - Mission Detail Usage.md"
                    ).read_text(encoding="utf-8"),
                )
                self.assertTrue(
                    (
                        Path(tmp)
                        / "provided-by"
                        / "tagby-backend"
                        / "PROVIDED BY - tagby-backend - Mission Detail Handler.md"
                    ).exists()
                )
                self.assertTrue((Path(tmp) / "used-by" / "tagby-app-2.0").exists())
                self.assertTrue((Path(tmp) / "provided-by" / "tagby-backend").exists())
            finally:
                harness.USED_BY_APP_DOCS_ROOT = old_used_by_root
                harness.PROVIDED_BY_BACKEND_DOCS_ROOT = old_backend_root
                harness.PROVIDED_BY_LEGACY_DOCS_ROOT = old_legacy_root

    def test_write_compact_nodes_writes_api_only_and_preserves_human_notes(self):
        usage = harness.AppUsage(
            path_const="homeCampaignInf",
            path="/campaign/summary/inf",
            http_method="GET",
            api_file="tagby-app-2.0/lib/data/network/api/home_async_api.dart",
            api_class="HomeAsyncApi",
            api_method="getHomeSummaryInf",
            repository_methods=["getHomeSummaryInf"],
            repository_callers=["tagby-app-2.0/lib/data/repository/remote/impl/home_repository.dart#getHomeSummaryInf"],
            business_callers=["tagby-app-2.0/lib/features/main_tab/home/home_bloc.dart"],
            screen_candidates=["tagby-app-2.0/lib/features/main_tab/home/home_screen.dart#HomeScreen"],
            usage_status="used",
            confidence="confirmed",
        )
        provider = harness.Provider(
            system="tagby-backend",
            path="/campaign/summary/inf",
            http_methods=["GET"],
            file="tagby-backend/application/api/src/endpoint/campaign/inf.py",
            symbol="get_campaign_summary_inf",
            confidence="confirmed",
        )
        node = harness.ApiNode(
            path="/campaign/summary/inf",
            http_method="GET",
            app_usages=[usage],
            backend_providers=[provider],
            provider_status="backend-only",
            migration_status="migrated",
            usage_status="used",
            confidence="confirmed",
        )
        with tempfile.TemporaryDirectory() as tmp:
            docs_root = Path(tmp) / "apis"
            docs_root.mkdir(parents=True)
            existing_path = harness.node_path(node, docs_root)
            existing_path.write_text(
                """# old

## Human Notes
- Purpose: keep this
- Policy: keep policy

## Old Section
old
""",
                encoding="utf-8",
            )

            written = harness.write_compact_nodes([node], approved_by="test", docs_root=docs_root)
            content = written[0].read_text(encoding="utf-8")

            self.assertEqual(
                [
                    existing_path,
                    Path(tmp) / "repos" / "tagby-app-2.0.md",
                    Path(tmp) / "repos" / "tagby-backend.md",
                    Path(tmp) / "domains" / "campaign.md",
                ],
                written,
            )
            self.assertIn("## Summary", content)
            self.assertTrue(content.startswith("---\ntype: api\n"))
            self.assertIn('path: "/campaign/summary/inf"', content)
            self.assertIn('state: "active-backend"', content)
            self.assertIn('domain: "campaign"', content)
            self.assertIn('cleanup_status: "not-a-cleanup-candidate"', content)
            self.assertIn('  - "tagby-app-2.0"', content)
            self.assertIn('  - "tagby-backend"', content)
            self.assertIn("## Graph Links", content)
            self.assertIn("## App Usage", content)
            self.assertIn("## Server Provider", content)
            self.assertIn("## Side Effect Watch", content)
            self.assertIn("## Related APIs", content)
            self.assertIn("[[repos/tagby-app-2.0|tagby-app-2.0]]", content)
            self.assertIn("[[repos/tagby-backend|tagby-backend]]", content)
            self.assertIn("[[domains/campaign|domain: campaign]]", content)
            self.assertIn("- Purpose: keep this", content)
            self.assertIn("HomeAsyncApi.getHomeSummaryInf", content)
            self.assertIn("get_campaign_summary_inf", content)
            self.assertNotIn("## Old Section", content)
            self.assertFalse((Path(tmp) / "used-by").exists())
            self.assertTrue((Path(tmp) / "repos" / "tagby-app-2.0.md").exists())
            self.assertTrue((Path(tmp) / "repos" / "tagby-backend.md").exists())
            self.assertTrue((Path(tmp) / "domains" / "campaign.md").exists())
            self.assertIn("type: repo", (Path(tmp) / "repos" / "tagby-backend.md").read_text(encoding="utf-8"))
            self.assertIn("type: domain", (Path(tmp) / "domains" / "campaign.md").read_text(encoding="utf-8"))

    def test_required_node_paths_can_use_compact_mode(self):
        node = harness.ApiNode(
            path="/campaign/summary/inf",
            http_method="GET",
            app_usages=[harness.AppUsage(path_const="homeCampaignInf", path="/campaign/summary/inf")],
            backend_providers=[
                harness.Provider(
                    system="tagby-backend",
                    path="/campaign/summary/inf",
                    http_methods=["GET"],
                    file="backend.py",
                    symbol="handler",
                    confidence="confirmed",
                )
            ],
        )

        full_paths = harness.required_node_paths([node], Path("/tmp/apis"), node_mode="full")
        compact_paths = harness.required_node_paths([node], Path("/tmp/apis"), node_mode="compact")

        self.assertGreater(len(full_paths), 0)
        self.assertEqual(
            [
                harness.node_path(node, Path("/tmp/apis")),
                Path("/tmp/repos/tagby-app-2.0.md"),
                Path("/tmp/repos/tagby-backend.md"),
                Path("/tmp/domains/campaign.md"),
            ],
            compact_paths,
        )

    def test_related_api_map_links_migration_counterparts_and_same_repository_flow(self):
        first = harness.ApiNode(
            path="/legacy/path",
            http_method="GET",
            app_usages=[
                harness.AppUsage(
                    path_const="legacyPath",
                    path="/legacy/path",
                    repository_methods=["loadThing"],
                    usage_status="used",
                )
            ],
        )
        second = harness.ApiNode(
            path="/backend/path",
            http_method="GET",
            app_usages=[
                harness.AppUsage(
                    path_const="backendPath",
                    path="/backend/path",
                    repository_methods=["loadThing"],
                    usage_status="used",
                )
            ],
        )
        first.migration_links = [
            harness.MigrationLink(
                status="migrated-via-app-wrapper",
                counterpart_key="GET /backend/path",
                counterpart_path="/backend/path",
                direction="legacy-to-backend",
                evidence="test",
                confidence="confirmed",
            )
        ]

        related = harness.related_api_map([first, second])
        rendered = harness.render_related_apis(related[first.key])

        self.assertIn("migration-counterpart", rendered)
        self.assertIn("same-app-flow", rendered)
        self.assertIn("[[apis/API - GET backend path|GET /backend/path]]", rendered)

    def test_related_api_map_ignores_screen_only_and_generic_repository_matches(self):
        first = harness.ApiNode(
            path="/first",
            http_method="GET",
            app_usages=[
                harness.AppUsage(
                    path_const="first",
                    path="/first",
                    repository_methods=["request"],
                    screen_candidates=["tagby-app-2.0/lib/features/home/home_screen.dart#HomeScreen"],
                    usage_status="used",
                )
            ],
        )
        second = harness.ApiNode(
            path="/second",
            http_method="GET",
            app_usages=[
                harness.AppUsage(
                    path_const="second",
                    path="/second",
                    repository_methods=["request"],
                    screen_candidates=["tagby-app-2.0/lib/features/home/home_screen.dart#HomeScreen"],
                    usage_status="used",
                )
            ],
        )

        related = harness.related_api_map([first, second])

        self.assertEqual([], related[first.key])
        self.assertEqual([], related[second.key])

    def test_auto_block_update_preserves_human_notes(self):
        node = harness.ApiNode(
            path="/campaign/mission/detail/inf",
            http_method="GET",
            app_usages=[
                harness.AppUsage(
                    path_const="campaignMissionDetailInf",
                    path="/campaign/mission/detail/inf",
                    http_method="GET",
                    api_file="tagby-app-2.0/lib/data/network/api/campaign_mission_management_api.dart",
                    api_method="getCampaignMissionDetailInf",
                    usage_status="used",
                    confidence="confirmed",
                )
            ],
        )
        existing = """# GET /campaign/mission/detail/inf

## Human Notes
- policy: keep me

## App Usage Auto
<!-- AUTO:APP_USAGE_START -->
old
<!-- AUTO:APP_USAGE_END -->
"""
        updated = harness.update_existing_node(existing, node)
        self.assertIn("- policy: keep me", updated)
        self.assertIn("campaignMissionDetailInf", updated)
        self.assertIn("## Used By", updated)
        self.assertIn("<!-- AUTO:USED_BY_START -->", updated)
        self.assertNotIn("## App Usage Auto", updated)
        self.assertNotIn("\nold\n", updated)

    def test_preflight_requires_human_when_node_missing(self):
        node = harness.ApiNode(path="/campaign/mission/detail/inf", http_method="GET")
        with tempfile.TemporaryDirectory() as tmp:
            result = harness.preflight_status([node], Path(tmp))
        self.assertEqual("missing-node", result["status"])
        self.assertTrue(result["requires_human"])
        self.assertIn("write_command", result)
        self.assertIn("missing_paths", result)

    def test_preflight_is_ready_when_node_exists(self):
        node = harness.ApiNode(path="/campaign/mission/detail/inf", http_method="GET")
        with tempfile.TemporaryDirectory() as tmp:
            harness.write_nodes([node], approved_by="test", docs_root=Path(tmp))
            result = harness.preflight_status([node], Path(tmp))
        self.assertEqual("ready", result["status"])
        self.assertFalse(result["requires_human"])

    def test_preflight_requires_human_when_api_not_discovered(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = harness.preflight_status([], Path(tmp))
        self.assertEqual("not-discovered", result["status"])
        self.assertTrue(result["requires_human"])

    def test_filter_nodes_limits_by_api_path(self):
        nodes = [
            harness.ApiNode(path="/campaign/mission/detail/inf", http_method="GET"),
            harness.ApiNode(path="/campaign/mission/list/inf", http_method="GET"),
        ]
        filtered = harness.filter_nodes(nodes, "/campaign/mission/list/inf")
        self.assertEqual(1, len(filtered))
        self.assertEqual("/campaign/mission/list/inf", filtered[0].path)

    def test_fastapi_root_file_does_not_become_path_prefix(self):
        root_file = Path("/repo/tagby-backend/application/api/src/endpoint/agent.py")
        nested_file = Path("/repo/tagby-backend/application/api/src/endpoint/campaign/mission.py")
        package_file = Path("/repo/tagby-backend/application/api/src/endpoint/point/__init__.py")

        self.assertEqual("", harness.infer_fastapi_domain_prefix(root_file))
        self.assertEqual("/campaign", harness.infer_fastapi_domain_prefix(nested_file))
        self.assertEqual("", harness.infer_fastapi_domain_prefix(package_file))

    def test_backend_scan_resolves_included_router_parent_prefix_and_router_alias(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            endpoint = root / "application/api/src/endpoint/campaign"
            endpoint.mkdir(parents=True)
            (endpoint / "__init__.py").write_text(
                """
from .inf import legacy_router as inf_legacy_router

router = TagbyRouter(prefix="/campaign", tags=["campaign"])
router.include_router(inf_legacy_router)
""",
                encoding="utf-8",
            )
            (endpoint / "inf.py").write_text(
                """
legacy_router = TagbyRouter(prefix="", tags=["summary"])

@legacy_router.get("/summary/inf")
async def get_campaign_summary_inf():
    pass
""",
                encoding="utf-8",
            )

            providers = harness.scan_backend(root)

            self.assertIn("/campaign/summary/inf", providers)
            self.assertEqual("get_campaign_summary_inf", providers["/campaign/summary/inf"][0].symbol)

    def test_backend_scan_resolves_absolute_module_dotted_router_include(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            endpoint = root / "application/api/src/endpoint/auth"
            endpoint.mkdir(parents=True)
            (endpoint / "__init__.py").write_text(
                """
from src.endpoint import TagbyRouter
from src.endpoint.auth import inf

router = TagbyRouter(prefix="/auth", tags=["auth"])
router.include_router(inf.router)
""",
                encoding="utf-8",
            )
            (endpoint / "inf.py").write_text(
                """
router = TagbyRouter(prefix="/inf", tags=["inf"])

@router.post("/register")
async def register_influencer():
    pass
""",
                encoding="utf-8",
            )

            providers = harness.scan_backend(root)

            self.assertIn("/auth/inf/register", providers)

    def test_legacy_scan_discovers_django_paths_drf_defaults_and_detail_actions(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            urls = root / "tagby_api/config/urls.py"
            views = root / "tagby_api/views"
            urls.parent.mkdir(parents=True)
            views.mkdir(parents=True)
            urls.write_text(
                """
router.register(r"campaign", views.CampaignViewSet, basename="campaign")
router.register(r"campaign-apply", views.CampaignApplyViewSet, basename="campaign-apply")
urlpatterns += [
    path(r"action/", views.set_action_log, name="collect-action-log-front"),
]
""",
                encoding="utf-8",
            )
            (views / "campaign.py").write_text(
                """
class CampaignApplyViewSet(viewsets.ModelViewSet):
    def create(self, *args, **kwargs):
        pass

class CampaignViewSet(viewsets.ModelViewSet):
    @action(detail=True, methods=["get"], url_path="inf", url_name="inf")
    def get_campaign_info_for_inf(self, *args, **kwargs):
        pass
""",
                encoding="utf-8",
            )

            providers = harness.scan_legacy(root)

            self.assertIn("/action/", providers)
            self.assertIn("/campaign-apply/", providers)
            self.assertIn("/campaign/{pk}/inf", providers)

    def test_legacy_action_allows_intermediate_decorators(self):
        body = """
    @action(detail=False, methods=["get"], url_path="me")
    @method_decorator(inf_token_required)
    def me(self, *args, **kwargs):
        pass
"""

        actions = harness.find_drf_actions(body)

        self.assertEqual("me", actions[0]["url_path"])
        self.assertEqual(["GET"], actions[0]["methods"])

    def test_matching_providers_uses_known_path_aliases(self):
        provider = harness.Provider(
            system="tagby-backend",
            path="/sns/tiktok",
            http_methods=["POST"],
            file="backend.py",
            symbol="register_tiktok",
            confidence="confirmed",
        )

        matched = harness.matching_providers("/sns/tiktok-auth/", {"/sns/tiktok": [provider]})

        self.assertEqual([provider], matched)

    def test_matching_providers_can_filter_by_http_method(self):
        post_provider = harness.Provider(
            system="tagby-backend",
            path="/sns/tiktok",
            http_methods=["POST"],
            file="backend.py",
            symbol="register_tiktok",
            confidence="confirmed",
        )
        put_provider = harness.Provider(
            system="tagby-backend",
            path="/sns/tiktok",
            http_methods=["PUT"],
            file="backend.py",
            symbol="relogin_tiktok",
            confidence="confirmed",
        )

        matched = harness.matching_providers(
            "/sns/tiktok-auth/",
            {"/sns/tiktok": [post_provider, put_provider]},
            method="POST",
        )

        self.assertEqual([post_provider], matched)

    def test_path_match_key_normalizes_route_params(self):
        self.assertEqual(
            harness.normalize_match_key("/campaign/{campaignIdx}/inf/"),
            harness.normalize_match_key("/campaign/{campaign_idx}/inf"),
        )
        self.assertEqual(
            harness.normalize_match_key("/campaign/<int:campaign_idx>/inf"),
            harness.normalize_match_key("/campaign/:campaignIdx/inf/"),
        )

    def test_scope_filters_active_review_inventory(self):
        active = harness.ApiNode(
            path="/active",
            http_method="GET",
            app_usages=[harness.AppUsage(path_const="active", path="/active", usage_status="used")],
            usage_status="used",
            provider_status="backend-only",
        )
        provider_only = harness.ApiNode(
            path="/provider-only",
            http_method="GET",
            backend_providers=[
                harness.Provider("tagby-backend", "/provider-only", ["GET"], "backend.py", "handler", "confirmed")
            ],
            usage_status="provider-only",
            provider_status="backend-only",
        )
        app_only = harness.ApiNode(
            path="/app-only",
            http_method="GET",
            app_usages=[harness.AppUsage(path_const="appOnly", path="/app-only", usage_status="used")],
            usage_status="used",
            provider_status="app-only",
        )

        self.assertEqual(["/active", "/app-only"], [n.path for n in harness.filter_nodes_by_scope([active, provider_only, app_only], "active")])
        self.assertEqual(["/app-only"], [n.path for n in harness.filter_nodes_by_scope([active, provider_only, app_only], "review")])
        self.assertEqual(["/provider-only"], [n.path for n in harness.filter_nodes_by_scope([active, provider_only, app_only], "inventory")])

    def test_reports_root_for_scope_keeps_target_root_and_nests_expansion_reports(self):
        base = Path("/tmp/reports")

        self.assertEqual(base, harness.reports_root_for_scope("target", base))
        self.assertEqual(base, harness.reports_root_for_scope("inventory", base))
        self.assertEqual(base / "active", harness.reports_root_for_scope("active", base))
        self.assertEqual(base / "review", harness.reports_root_for_scope("review", base))

    def test_report_api_label_can_avoid_unresolved_wiki_links(self):
        node = harness.ApiNode(path="/campaign/mission/detail/inf", http_method="GET")

        self.assertIn("[[", harness.report_api_label(node))
        self.assertEqual("`[API] GET /campaign/mission/detail/inf`", harness.report_api_label(node, link_nodes=False))

    def test_migration_link_detects_app_wrapper_replacement(self):
        legacy = harness.ApiNode(
            path="/legacy/path",
            http_method="GET",
            app_usages=[
                harness.AppUsage(
                    path_const="legacyPath",
                    path="/legacy/path",
                    http_method="GET",
                    api_method="loadThing",
                    usage_status="declared-only",
                )
            ],
            legacy_providers=[
                harness.Provider(
                    system="tagby-api-2.0",
                    path="/legacy/path",
                    http_methods=["GET"],
                    file="legacy.py",
                    symbol="Legacy.load_thing",
                    confidence="confirmed",
                )
            ],
        )
        backend = harness.ApiNode(
            path="/backend/path",
            http_method="GET",
            app_usages=[
                harness.AppUsage(
                    path_const="backendPath",
                    path="/backend/path",
                    http_method="GET",
                    api_method="loadThingNew",
                    repository_methods=["loadThing"],
                    usage_status="used",
                )
            ],
            backend_providers=[
                harness.Provider(
                    system="tagby-backend",
                    path="/backend/path",
                    http_methods=["GET"],
                    file="backend.py",
                    symbol="load_thing",
                    confidence="confirmed",
                )
            ],
        )

        harness.attach_migration_links([legacy, backend])

        self.assertEqual("migrated-via-app-wrapper", legacy.migration_links[0].status)
        self.assertEqual("GET /backend/path", legacy.migration_links[0].counterpart_key)
        self.assertEqual("migrated-via-app-wrapper", backend.migration_links[0].status)

    def test_app_scan_matches_repository_api_class_not_method_name_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            constants = root / "lib/common/constant/urls_const.dart"
            api_file = root / "lib/data/network/api/foo_api.dart"
            repository = root / "lib/data/repository/remote/impl/foo_repository.dart"
            feature = root / "lib/features/foo/foo_bloc.dart"
            for path in [constants, api_file, repository, feature]:
                path.parent.mkdir(parents=True, exist_ok=True)
            constants.write_text(
                """
class ApiPaths {
  static const String firstPath = "/first";
  static const String secondPath = "/second";
}
""",
                encoding="utf-8",
            )
            api_file.write_text(
                """
abstract class FirstApi {
  @GET(ApiPaths.firstPath)
  Future<Message> getThing();
}

abstract class SecondApi {
  @GET(ApiPaths.secondPath)
  Future<Message> getThing();
}
""",
                encoding="utf-8",
            )
            repository.write_text(
                """
class FooRepository {
  final SecondApi secondApi;

  Future<ResultData<Message>> loadSecond({
    required int id,
  }) => request(secondApi.getThing());
}
""",
                encoding="utf-8",
            )
            feature.write_text(
                """
class FooBloc {
  void load() {
    // loadFirst();
    repository.loadSecond();
  }
}
""",
                encoding="utf-8",
            )

            usages = harness.scan_app(root)
            first = usages["/first"][0]
            second = usages["/second"][0]

            self.assertEqual("FirstApi", first.api_class)
            self.assertEqual("declared-only", first.usage_status)
            self.assertEqual([], first.repository_callers)
            self.assertEqual("SecondApi", second.api_class)
            self.assertEqual("used", second.usage_status)
            self.assertEqual(["loadSecond"], second.repository_methods)
            self.assertTrue(any(path.endswith("foo_bloc.dart") for path in second.business_callers))

    def test_app_scan_uses_route_audit_for_companion_screen_candidates(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            paths = [
                root / "docs/route-exposure-audit-2026-06-24.md",
                root / "lib/common/constant/urls_const.dart",
                root / "lib/data/network/api/foo_api.dart",
                root / "lib/data/repository/remote/impl/foo_repository.dart",
                root / "lib/features/foo/foo_bloc.dart",
                root / "lib/features/foo/foo_screen.dart",
                root / "lib/features/foo/old_screen.dart",
            ]
            for path in paths:
                path.parent.mkdir(parents=True, exist_ok=True)
            paths[0].write_text(
                """
# route audit

## 실제 사용 중으로 봐야 하는 주요 화면

| 화면 | 진입 방식 | 판단 |
|---|---|---|
| `FooScreen` | `FooRoute` | 실제 사용 |

## 실제 화면 기준 미노출/레거시 후보

| 화면/Route | 파일 | 판단 |
|---|---|---|
| `OldScreen` | old_screen.dart | 미노출 |
""",
                encoding="utf-8",
            )
            paths[1].write_text(
                """
class ApiPaths {
  static const String fooPath = "/foo";
}
""",
                encoding="utf-8",
            )
            paths[2].write_text(
                """
abstract class FooApi {
  @GET(ApiPaths.fooPath)
  Future<Message> loadFoo();
}
""",
                encoding="utf-8",
            )
            paths[3].write_text(
                """
class FooRepository {
  final FooApi api;
  Future<ResultData<Message>> loadFoo() => request(api.loadFoo());
}
""",
                encoding="utf-8",
            )
            paths[4].write_text(
                """
class FooBloc {
  void refresh() => FooRepository.instance.loadFoo();
}
""",
                encoding="utf-8",
            )
            paths[5].write_text("class FooScreen extends BaseScreen<FooBloc> {}\n", encoding="utf-8")
            paths[6].write_text("class OldScreen extends StatelessWidget {}\n", encoding="utf-8")

            usage = harness.scan_app(root)["/foo"][0]

            self.assertTrue(any("foo_screen.dart#FooScreen" in candidate for candidate in usage.screen_candidates))
            self.assertFalse(any("OldScreen" in candidate for candidate in usage.screen_candidates))
            self.assertTrue(usage.screen_audit_file.endswith("route-exposure-audit-2026-06-24.md"))


if __name__ == "__main__":
    unittest.main()
