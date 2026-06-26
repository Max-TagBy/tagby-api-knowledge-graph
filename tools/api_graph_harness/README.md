# Tagby API Graph Harness

This harness builds an Obsidian API knowledge graph from code in:

- `tagby-app-2.0`
- `tagby-api-2.0`
- `tagby-backend`

The API node is the center of the graph. Usage, provider, impact, related API, migration, cleanup, and deprecated review signals are attached to that node.

The goal is project-wide API visibility:

- backend developers can see where an API is used by app logic and screens
- app developers can see where a called API is implemented
- agents can inspect side effects before changing endpoint, repository, service, or screen code
- migration and cleanup decisions reuse the same API graph instead of separate docs

Generated Obsidian nodes live under:

- `api-knowledge-graph/apis`
- `api-knowledge-graph/repos`
- `api-knowledge-graph/domains`
- `api-knowledge-graph/used-by/tagby-app-2.0`
- `api-knowledge-graph/provided-by/tagby-api-2.0`
- `api-knowledge-graph/provided-by/tagby-backend`
- `api-knowledge-graph/reports`

Node filenames use short graph-readable labels:

- `API - GET campaign mission list inf`
- `USED BY - tagby-app-2.0 - Joined Campaigns`
- `PROVIDED BY - tagby-backend - Mission List Handler`
- `PROVIDED BY - tagby-api-2.0 - Pre Posting Submit Provider`

## Commands

```bash
python3 tools/api_graph_harness/api_graph_harness.py scan
python3 tools/api_graph_harness/api_graph_harness.py check
python3 tools/api_graph_harness/api_graph_harness.py preflight --api /campaign/mission/detail/inf
python3 tools/api_graph_harness/api_graph_harness.py write --approved-by <name>
python3 tools/api_graph_harness/api_graph_harness.py write --api /campaign/mission/detail/inf --approved-by <name>
python3 tools/api_graph_harness/api_graph_harness.py scan --scope active
python3 tools/api_graph_harness/api_graph_harness.py write --scope active --reports-only --approved-by <name>
python3 tools/api_graph_harness/api_graph_harness.py write --scope review --reports-only --approved-by <name>
python3 tools/api_graph_harness/api_graph_harness.py write --scope inventory --approved-by <name>
python3 tools/api_graph_harness/api_graph_harness.py write --scope active --node-mode compact --approved-by <name>
python3 tools/api_graph_harness/api_graph_harness.py scan --scope all
```

`write` refuses to modify Obsidian nodes unless `--approved-by` is provided. This is the human approval gate before node creation/update work.
The default scope is the initial Mission/Campaign target set.

Use `--reports-only` before expanding graph nodes. This updates review tables without creating dozens or hundreds of Obsidian nodes:

- `write --scope active --reports-only`: writes `api-knowledge-graph/reports/active/*`
- `write --scope review --reports-only`: writes `api-knowledge-graph/reports/review/*`
- `write --scope inventory`: writes only the provider inventory report

Use `--node-mode compact` for the first useful graph expansion. It writes only API nodes under `api-knowledge-graph/apis` and puts app usage, backend provider, legacy provider, and side-effect checks into the API document itself. Full mode is still available when detailed `used-by` and `provided-by` graph nodes are needed later.

Compact mode API/repo/domain nodes include generated frontmatter for Obsidian Properties, Bases, Dataview, and Graph color groups. Use the harness to update these fields; do not edit generated metadata by hand unless the harness is being fixed.

Compact mode also writes lightweight Graph connector nodes:

- `api-knowledge-graph/repos/*`
- `api-knowledge-graph/domains/*`

These are intentionally simple hub nodes so Graph view can show connected API clusters without expanding every implementation detail node.

Compact API nodes also include `Related APIs` links. These links are generated only from code-backed relationships:

- `migration-counterpart`: a legacy/backend counterpart discovered by the migration scan
- `provider-alias`: an app endpoint maps to a different provider/API path
- `same-app-flow`: two endpoints share the same non-generic app repository method

Screen-only matches are intentionally not linked because they make the graph noisy.

## Project Graph Workflow

Korean and English end-user instructions live in `api-knowledge-graph/README.md`.

Operationally, use this order:

1. Run `write --scope active --reports-only --approved-by <name>` to refresh review reports.
2. Run `write --scope active --node-mode compact --approved-by <name>` to refresh API, repo, and domain nodes.
3. For general API work, open the matching `api-knowledge-graph/apis/API - ...` node and confirm `Graph Links`, `App Usage`, `Server Provider`, `Change Impact`, `Related APIs`, and `Side Effect Watch`.
4. For repo-level review, open `api-knowledge-graph/repos/<repo-name>.md` and use backlinks or Local Graph depth 2.
5. For domain-level review, open `api-knowledge-graph/domains/<domain>.md` and use backlinks or Local Graph depth 2.
6. For migration cleanup, review `api-knowledge-graph/reports/active/migration-review.md` and `api-knowledge-graph/reports/active/cleanup-review.md`, then make the final decision from the API node.

Do not delete or migrate code from a report row alone. Reports identify review candidates; the API node is the decision surface.

To add another repo later, extend the scanner so it emits the same API usage/provider facts, then connect it through `repos/<repo-name>`. Avoid creating repo-specific custom document shapes unless the common API node structure cannot represent the facts.

New repo scanner checklist:

- Add a repo root constant, for example `WEB_ROOT = ROOT / "tagby-web"`.
- Decide whether the repo is a client, provider, or mixed repo.
- For client repos, emit API usage facts: method, endpoint, API client symbol, service/repository caller, screen/page/job entrypoint.
- For provider repos, emit provider facts: method, route, handler/controller symbol, source file, auth/permission hint when available.
- Merge facts into existing API nodes by normalized method + path.
- Generate or update `repos/<repo-name>` connector links from compact API nodes.
- Keep endpoint nodes as the center; do not create a separate graph model per repo.
- Add tests for dynamic route params, base URL/prefix handling, declared-only usage, and provider-only routes.
- Run `write --scope active --reports-only --approved-by <name>` before graph expansion to inspect false positives.
- Run `write --scope active --node-mode compact --approved-by <name>` after the scan quality is acceptable.

Use scopes intentionally:

- `target`: initial Mission/Campaign graph set
- `active`: client-used APIs and cleanup candidates; recommended for graph expansion after reports are reviewed
- `review`: human-review APIs such as app-only, active legacy, declared-but-unused, and wrapper migrations
- `inventory`: provider inventory reports only; does not write graph nodes
- `all`: debug scan of every discovered API; do not use for routine graph writes

`preflight --api <path>` is the required before-work gate for agents:

- if the node exists, read it before changing code
- if code can discover the API but any graph node is missing, ask a human before writing it
- if code cannot discover the API, ask a human before creating an unverified node

API nodes link to app/provider nodes in full mode and to related API nodes in compact mode with Obsidian wiki links so Graph view can show actual edges.

## Screen Candidate Source

For `tagby-app-2.0`, UI entrypoints are not based only on `AutoRoute` registration or raw filename matching.

The harness reads the latest `tagby-app-2.0/docs/route-exposure-audit-*.md` file and uses only screens/routes classified as actually reachable by the route audit. This lets `Used By` nodes show a more useful chain:

```text
API endpoint -> API client -> client/repository method -> feature logic -> route-audit-confirmed UI entrypoint
```

If a screen audit snapshot is stale, regenerate/update `docs/route-exposure-audit-YYYY-MM-DD.md` first, then run `write` again.

## Migration Map

API nodes include a generated `Migration Map` section. It is conservative:

- exact same legacy/backend path: `exact-path-mapped`
- legacy app API client method now flowing through a backend-backed repository wrapper: `migrated-via-app-wrapper`
- no counterpart discovered from code: `backend-missing` or `legacy-not-found`

Treat `backend-missing` as a migration review item, not proof that no backend implementation exists. It means the harness did not find a code-backed exact path or app wrapper replacement.

## Reports

The harness writes review reports under `api-knowledge-graph/reports`:

- `active-api-review.md`
- `app-provider-missing.md`
- `cleanup-review.md`
- `migration-review.md`
- `deprecated-review.md`
- `provider-inventory.md`

Recommended Obsidian Graph groups:

- if opening `api-knowledge-graph` as the Obsidian vault: `path:apis`, `path:repos`, `path:domains`
- if opening the parent `tagby` folder as the Obsidian vault: `path:api-knowledge-graph/apis`, `path:api-knowledge-graph/repos`, `path:api-knowledge-graph/domains`

## Contract

- Code scan results update only `AUTO` blocks.
- Human notes are preserved.
- Missing nodes are reported by `check`.
- Static analysis never deletes code. It only marks cleanup candidates.
- API nodes keep the endpoint as the visible label, for example `API - GET campaign mission list inf`.
- The exact endpoint remains in the document title, for example `# [API] GET /campaign/mission/list/inf`.
