# Tagby Agent Work Rules

## API Knowledge Graph Gate

Before changing API, route, repository, service, migration, or app/admin screen code related to `tagby-app-2.0`, `tagby-admin-front`, `tagby-frontend`, `tagby-api-2.0`, or `tagby-backend`, run a preflight against the relevant API path:

```bash
python3 tools/api_graph_harness/api_graph_harness.py preflight --api /example/path
```

Follow the result:

- `ready`: open and read the matching Obsidian API node before editing code.
- `missing-node`: the harness found code-backed facts but the Obsidian node is missing. Ask the human owner before creating/updating it.
- `not-discovered`: do not invent a node. Ask the human owner which API or behavior should be linked.

Node writes must be explicit:

```bash
python3 tools/api_graph_harness/api_graph_harness.py write --api /example/path --approved-by <name>
```

For graph expansion, prefer scoped writes:

- First run `write --scope active --reports-only --approved-by <name>` or `write --scope review --reports-only --approved-by <name>` and review the report rows before creating graph nodes.
- For the first useful graph expansion, use `write --scope active --node-mode compact --approved-by <name>` so API nodes contain app usage, provider, and side-effect information without creating extra graph nodes.
- `--scope active`: client-used APIs; preferred graph expansion scope
- `--scope review`: migration/cleanup review candidates
- `--scope inventory`: provider inventory reports only
- `--scope all`: debug scan only; avoid routine graph writes

For `tagby-admin-front` dead-route/API review, regenerate route reachability before refreshing API graph reports:

```bash
python3 tools/admin_route_audit/admin_route_audit.py report
python3 tools/api_graph_harness/api_graph_harness.py write --scope active --node-mode compact --approved-by <name>
```

Use `api-knowledge-graph/reports/active/admin-front-route-api-review.md` to filter `Route status = url_only_candidate_dead`. The stricter section is `APIs Only Seen In Dead Admin Routes`.

Do not edit generated `AUTO` blocks by hand unless fixing the harness. Human notes, policy, migration decisions, and delete decisions must be preserved.

For app screen impact, the harness reads the latest `tagby-app-2.0/docs/route-exposure-audit-*.md` snapshot. If the screen flow changed, update the route exposure audit before trusting or regenerating `UI entrypoints`.

For `tagby-frontend`, the harness scans literal API paths from `apps/**` and `packages/api/src/**` across `fastApi`, `authFastApi`, `fastAsyncAPI`, `syncAPI`, `asyncAPI`, `tagbyAPI`, `axios`, and package service clients. It links API usage to `tagby-frontend`, but route reachability/dead-screen status for that monorepo is not yet classified.

For migration work, read the API node's generated `Migration Map` before editing. `migrated-via-app-wrapper` means the app appears to have moved through a backend-backed repository wrapper. `backend-missing` is only a static-analysis review flag, not permission to delete legacy code.

Generated node naming rules:

- API nodes must expose the HTTP method and endpoint, e.g. `API - GET campaign mission list inf` with title `# [API] GET /campaign/mission/list/inf`.
- Used-by nodes must include the client repo, e.g. `USED BY - tagby-app-2.0 - Joined Campaigns`.
- Provider nodes must include the provider repo, e.g. `PROVIDED BY - tagby-backend - Mission List Handler`.
- Legacy provider nodes must include `tagby-api-2.0`, e.g. `PROVIDED BY - tagby-api-2.0 - Pre Posting Submit Provider`.
- Exact paths, repository names, symbols, and source files belong inside the node body, not in long Graph labels.

## Deletion and Migration Safety

- Static analysis can mark cleanup candidates, but it must not delete code.
- Legacy and backend providers must not be linked by guesswork.
- If an API is missing from one side, mark it as missing/unverified and ask before migration or deletion.
- Obsidian Graph colors should be grouped by folder path, not filename prefix:
  - `path:api-knowledge-graph/apis`
  - `path:api-knowledge-graph/used-by`
  - `path:api-knowledge-graph/provided-by/tagby-backend`
  - `path:api-knowledge-graph/provided-by/tagby-api-2.0`
- After API-related work, run:

```bash
python3 tools/api_graph_harness/api_graph_harness.py check
python3 -m unittest discover -s tools/api_graph_harness/tests
```
