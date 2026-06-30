import tempfile
import unittest
from pathlib import Path

import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import admin_route_audit as audit


class AdminRouteAuditTest(unittest.TestCase):
    def test_classifies_direct_depth_dead_and_orphan_routes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "src/router/tagby").mkdir(parents=True)
            (root / "src/navigation/vertical").mkdir(parents=True)
            (root / "src/views/live").mkdir(parents=True)
            (root / "src/views/depth").mkdir(parents=True)
            (root / "src/views/dead").mkdir(parents=True)

            (root / "src/router/tagby/index.js").write_text(
                """
export default [
  { path: "/live", name: "live-list", component: () => import("@/views/live/View.vue") },
  { path: "/live/detail/:idx", name: "live-detail", component: () => import("@/views/depth/View.vue") },
  { path: "/live/returned-detail/:idx", name: "returned-detail", component: () => import("@/views/depth/View.vue") },
  { path: "/dead", name: "dead-page", component: () => import("@/views/dead/View.vue") },
]
""",
                encoding="utf-8",
            )
            (root / "src/navigation/vertical/tagby.js").write_text(
                """
export default [
  { title: "Live", route: "live-list" },
  { title: "Missing", route: "missing-route" },
]
""",
                encoding="utf-8",
            )
            (root / "src/views/live/View.vue").write_text(
                """
<template>
  <BLink :to="{ name: 'live-detail', params: { idx: 1 } }" />
  <BLink :to="{ name: getRouterName(), params: { idx: 1 } }" />
</template>
<script>
export default {
  setup() {
    const getRouterName = () => "returned-detail"
    return { getRouterName }
  },
}
</script>
""",
                encoding="utf-8",
            )
            (root / "src/views/depth/View.vue").write_text("<template />", encoding="utf-8")
            (root / "src/views/dead/View.vue").write_text("<template />", encoding="utf-8")

            result = audit.classify_routes(root)
            statuses = {route["name"]: route["status"] for route in result["routes"]}

            self.assertEqual("live_direct", statuses["live-list"])
            self.assertEqual("live_depth", statuses["live-detail"])
            self.assertEqual("live_depth", statuses["returned-detail"])
            self.assertEqual("url_only_candidate_dead", statuses["dead-page"])
            self.assertEqual(["missing-route"], result["orphan_nav_routes"])


if __name__ == "__main__":
    unittest.main()
