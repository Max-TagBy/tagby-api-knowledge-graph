# Tagby API Knowledge Graph

This Obsidian graph links API contracts across:

- `tagby-app-2.0`
- `tagby-admin-front`
- `tagby-api-2.0`
- `tagby-backend`

The API node is the center of the graph. Every API should answer:

- what endpoint this is
- who provides it
- who uses it
- whether it migrated from `tagby-api-2.0` to `tagby-backend`
- whether unused or deprecated code can be cleaned up

The primary goal is not only migration. The graph is a project-wide API map for humans and agents:

- backend developers can see where their API is used in app logic and screens
- app developers can see where the API they call is implemented
- agents can inspect likely side effects before changing API, repository, service, or screen code
- migration and cleanup work can use the same graph without creating a separate documentation system

## Graph Model

The compact graph uses a small set of node types:

- `API`: one HTTP method + endpoint contract
- `repo`: project connector such as `tagby-app-2.0`, `tagby-backend`, `tagby-api-2.0`
- `domain`: endpoint domain connector such as `campaign`, `auth`, `commerce`
- `report`: generated review tables for migration, cleanup, deprecated, and provider inventory checks

The intended connection shape is:

```text
API -> repo
API -> domain
API -> related API
```

This keeps the graph readable. Implementation details stay inside the API document unless full-mode detail nodes are explicitly needed.

Recommended reading by depth:

- Depth 0: the selected API
- Depth 1: repo/domain/related API links for immediate impact scope
- Depth 2: other APIs sharing the same repo or domain
- Depth 3+: broad project context; useful for exploration, not final decisions

Recommended Graph View:

- whole compact graph: `path:apis OR path:repos OR path:domains`
- one API impact review: open an API node, then use Local Graph depth 2
- repo-centered review: open `repos/tagby-backend`, `repos/tagby-api-2.0`, or `repos/tagby-app-2.0`
- domain-centered review: open `domains/campaign`, `domains/auth`, `domains/commerce`, etc.

## Node Folders

- `apis`: API contract center nodes
- `repos`: generated repo connector nodes for Graph view
- `domains`: generated endpoint-domain connector nodes for Graph view
- `provided-by/tagby-api-2.0`: legacy Django/DRF provider nodes
- `provided-by/tagby-backend`: FastAPI provider nodes
- `used-by/tagby-app-2.0`: current mobile app API usage nodes
- `used-by/tagby-admin-front`: admin web API usage nodes
- `reports`: migration, cleanup, and deprecated review reports

Future frontend clients should be added under `used-by/<repo-name>`.

## Graph Labels

Node filenames are prefixed so Graph view is readable:

- `API - ...`: API contract node
- `PROVIDED BY - tagby-api-2.0 - ...`: legacy provider node
- `PROVIDED BY - tagby-backend - ...`: backend provider node
- `USED BY - tagby-app-2.0 - ...`: mobile app usage node

Use these Graph groups for colors:

- `path:apis`
- `path:repos`
- `path:domains`
- `path:provided-by/tagby-backend`
- `path:provided-by/tagby-api-2.0`
- `path:used-by`

## Before Work

Agents should run:

```bash
python3 tools/api_graph_harness/api_graph_harness.py preflight --api /campaign/mission/detail/inf
```

If the node is missing, the harness searches the three projects and returns the discovered candidate. Human approval is required before writing the node.

## Admin Front Dead Route Review

For `tagby-admin-front`, route reachability is audited separately from API provider discovery:

```bash
python3 tools/admin_route_audit/admin_route_audit.py report
python3 tools/api_graph_harness/api_graph_harness.py write --scope active --node-mode compact --approved-by <name>
```

The route audit writes:

- `reports/admin-front-route-reachability.md`
- `reports/admin-front-route-reachability.json`

The API graph then reads the JSON and writes:

- `reports/active/admin-front-route-api-review.md`

Use `Route status = url_only_candidate_dead` to review APIs used by admin routes that are only reachable by direct URL entry. Use `APIs Only Seen In Dead Admin Routes` for the stricter deletion-review candidate list. Static analysis never proves deletion safety by itself; confirm owners and external usage before deleting API clients, routes, or providers.

## Tagby Frontend Scan

`tagby-frontend` is included in active API usage discovery. The scanner reads `apps/**` and `packages/api/src/**` and links literal API paths from common clients including `fastApi`, `authFastApi`, `fastAsyncAPI`, `syncAPI`, `asyncAPI`, `tagbyAPI`, `axios`, and package service calls such as `this.api.get(...)`.

The scan adds `tagby-frontend` backlinks to API nodes and writes `repos/tagby-frontend.md`. It does not yet classify per-app route reachability for the monorepo; frontend API rows without an entrypoint audit remain conservative in deletion review.

## Recommended Scopes

- `target`: initial Mission/Campaign graph set
- `active`: client-used APIs; recommended for graph expansion
- `review`: APIs that need migration or cleanup decisions
- `inventory`: provider inventory reports only
- `all`: debug scan only

Avoid routine `write --scope all`; it can turn the graph into a route dump.

Recommended expansion flow:

```bash
python3 tools/api_graph_harness/api_graph_harness.py write --scope active --reports-only --approved-by <name>
python3 tools/api_graph_harness/api_graph_harness.py write --scope review --reports-only --approved-by <name>
python3 tools/api_graph_harness/api_graph_harness.py write --scope active --node-mode compact --approved-by <name>
```

Review the scoped reports first. Create/update graph nodes with `write --scope active --node-mode compact` when the scan quality is good enough to inspect in Obsidian.

Compact mode keeps the graph simple: API nodes are the primary nodes, and each API document contains app usage, server provider, change impact, and side-effect checks. Detailed `used-by` and `provided-by` nodes are optional and can be generated later with full mode.

Compact mode also creates lightweight connector nodes:

- `repos/tagby-app-2.0`: APIs used by the app
- `repos/tagby-admin-front`: APIs used by the admin web
- `repos/tagby-backend`: APIs provided by the backend
- `repos/tagby-api-2.0`: APIs provided by the legacy API
- `domains/<name>`: APIs grouped by first endpoint path segment

These connector nodes exist so Obsidian Graph view shows connected clusters instead of isolated API dots.

In compact mode, API nodes are connected to other API nodes through `Related APIs`:

- `migration-counterpart`: related legacy/backend endpoint
- `provider-alias`: app endpoint and provider endpoint use different paths
- `same-app-flow`: endpoints share the same specific app repository method

Screen-only matches are not linked because they are too broad for impact review.

## How To Use - Korean

이 그래프의 기본 목적은 프로젝트 전체에서 API가 어떻게 사용되고, 어디서 제공되고, 어떤 변경 영향이 있는지 빠르게 보는 것입니다. 마이그레이션은 이 그래프의 주요 활용 사례 중 하나일 뿐입니다.

기본 원칙:

- API 변경 작업은 항상 `apis/API - ...` API 노드에서 시작합니다.
- backend 개발자는 `App Usage`와 `Change Impact`에서 app 사용처, business logic, screen 후보를 확인합니다.
- app 개발자는 `Server Provider`와 `Change Impact`에서 backend/legacy 구현 위치와 변경 영향을 확인합니다.
- repo별 영향은 `repos/*`, domain별 영향은 `domains/*` 로컬 그래프 depth 2로 봅니다.
- report는 후보 목록입니다. 최종 판단은 항상 API 노드에서 합니다.
- `provided-by/*`, `used-by/*`는 full mode 상세 노드입니다. compact 운영에서는 기본 그래프에 넣지 않아도 됩니다.

프로젝트 전체 적용 방식:

- 새 repo를 추가할 때는 scanner가 해당 repo의 API 사용처 또는 provider를 수집하게 확장합니다.
- API 노드는 계속 endpoint 중심으로 유지합니다.
- 새 repo는 `repos/<repo-name>` 허브로 연결합니다.
- 새 client/web/admin도 API 노드의 `App Usage` 또는 별도 usage 섹션으로 들어가야 합니다.
- repo별 커스텀 문서가 아니라, 동일한 API 노드 구조를 재사용합니다.

새 repo 연결 절차:

1. repo 역할을 정합니다.
   - client repo: API를 호출하는 앱, 웹, 어드민, 배치 등
   - provider repo: API를 제공하는 backend, legacy API, gateway 등
   - mixed repo: 호출과 제공이 모두 있는 repo
2. scanner가 수집해야 할 정보를 정합니다.
   - client repo: HTTP method, endpoint path, API client symbol, repository/service caller, screen/page/job entrypoint
   - provider repo: HTTP method, route path, handler/controller symbol, source file, auth/permission hint
3. 하네스에 repo root와 scan 함수를 추가합니다.
   - 새 repo facts는 기존 `ApiNode`의 usage/provider 정보로 합쳐져야 합니다.
   - 별도 문서 포맷을 만들기보다 기존 API 노드 섹션을 확장합니다.
4. graph connector를 확인합니다.
   - 새 repo는 `repos/<repo-name>` 노드로 생겨야 합니다.
   - API 노드의 `Graph Links`에 `[[repos/<repo-name>]]` 링크가 있어야 합니다.
   - endpoint 첫 segment 기준으로 `domains/<domain>`에도 연결돼야 합니다.
5. 보고서를 확인합니다.
   - provider가 안 잡히면 `app-provider-missing`
   - 사용처가 안 잡히면 cleanup/provider-only 후보
   - 기존 repo와 endpoint가 겹치면 migration/alias 후보
6. 검수 기준을 정합니다.
   - 새 repo에서 발견된 API가 실제 사용하는 API인지
   - dynamic path, base URL, proxy prefix 때문에 path가 틀어지지 않았는지
   - external API를 내부 API로 잘못 연결하지 않았는지
   - screen/page/job entrypoint가 실제 도달 가능한지

새 repo를 연결한 뒤 기대되는 모양:

```text
API -> repos/<new-repo>
API -> domains/<domain>
API -> related API, if migration/alias/same-flow evidence exists
```

새 repo를 붙일 때 피해야 할 것:

- repo마다 다른 문서 구조 만들기
- endpoint가 아닌 파일/함수 중심으로 API 노드를 만들기
- static scan 결과만 보고 삭제/마이그레이션 결정하기
- external API와 internal API를 같은 graph edge로 섞기

일반 개발 작업에서 보는 순서:

1. 변경하려는 endpoint의 API 노드를 엽니다.
2. `Graph Links`에서 repo/domain 영향 범위를 봅니다.
3. `App Usage`에서 앱 API client, repository method, business logic, screen 후보를 봅니다.
4. `Server Provider`에서 `tagby-backend`, `tagby-api-2.0` 구현 위치를 봅니다.
5. `Change Impact`에서 변경 영향 파일을 확인합니다.
6. `Related APIs`에서 같이 봐야 할 API를 확인합니다.

마이그레이션/삭제 작업은 아래 report에서 시작합니다.

- 마이그레이션 후보: `reports/active/migration-review.md`
- 삭제 후보: `reports/active/cleanup-review.md`

마이그레이션 후보를 볼 때:

- `backend-missing`: legacy API는 있는데 backend counterpart가 발견되지 않았습니다. backend 구현 또는 path alias 확인이 필요합니다.
- `legacy-not-found`: backend API는 있는데 legacy exact counterpart가 발견되지 않았습니다. 신규 backend API인지, renamed migration인지 확인합니다.
- `migrated-via-app-wrapper`: 앱 흐름상 backend API로 이동한 것으로 보입니다. legacy provider/API client 삭제 가능성을 검토합니다.
- `exact-path-mapped`: legacy와 backend에 같은 normalized endpoint가 있습니다. response/auth/side effect 호환성을 확인합니다.

삭제 후보를 볼 때:

- `declared-only`: app API declaration은 있지만 사용처가 발견되지 않았습니다. app/web/admin/외부 호출이 없는지 확인한 뒤 삭제를 판단합니다.
- `provider-only`: provider route는 있지만 app 사용처가 발견되지 않았습니다. 다른 client가 쓰는지 확인합니다.
- `app-provider-missing`: app은 호출하지만 provider가 발견되지 않았습니다. scanner miss, external API, path alias 가능성을 먼저 확인합니다.

## How To Use - English

The main purpose of this graph is to show how APIs are used, provided, and affected across the whole project. Migration is one important use case, not the only purpose.

Basic workflow:

- Start API-related work from the matching `apis/API - ...` node.
- Backend developers should check `App Usage` and `Change Impact` to see app logic and screen impact.
- App developers should check `Server Provider` and `Change Impact` to find backend/legacy implementation locations.
- Use `repos/*` Local Graph depth 2 for repo-level impact.
- Use `domains/*` Local Graph depth 2 for domain-level impact.
- Reports are candidate lists. Final decisions should be made from the API node.
- `provided-by/*` and `used-by/*` are full-mode detail nodes. In compact operation, they are optional.

Project-wide expansion model:

- When adding another repo, extend the scanner to collect that repo's API usage or provider facts.
- Keep API nodes endpoint-centered.
- Connect the new repo through a `repos/<repo-name>` hub.
- New clients such as web/admin should appear in the API node's usage/provider sections, not in a separate custom documentation shape.
- Reuse the same API node structure across projects.

New repo connection procedure:

1. Classify the repo role.
   - client repo: app, web, admin, batch, or worker code that calls APIs
   - provider repo: backend, legacy API, gateway, or service code that serves APIs
   - mixed repo: both calls and provides APIs
2. Define the facts the scanner must collect.
   - client repo: HTTP method, endpoint path, API client symbol, repository/service caller, screen/page/job entrypoint
   - provider repo: HTTP method, route path, handler/controller symbol, source file, auth/permission hint
3. Add the repo root and scanner function to the harness.
   - New repo facts should merge into the existing `ApiNode` usage/provider model.
   - Prefer extending the existing API node sections over creating a repo-specific document shape.
4. Check graph connectors.
   - The new repo should create `repos/<repo-name>`.
   - API nodes should link to `[[repos/<repo-name>]]` in `Graph Links`.
   - APIs should still connect to `domains/<domain>` by endpoint first segment.
5. Review reports.
   - missing provider facts should appear as `app-provider-missing`
   - missing usage facts should appear as cleanup/provider-only candidates
   - overlapping endpoints should appear as migration/alias candidates when evidence exists
6. Validate scan quality.
   - confirm discovered APIs are actually used/provided
   - check dynamic path, base URL, and proxy prefix normalization
   - do not connect external APIs as internal API edges
   - confirm screen/page/job entrypoints are actually reachable

Expected graph shape after adding a repo:

```text
API -> repos/<new-repo>
API -> domains/<domain>
API -> related API, if migration/alias/same-flow evidence exists
```

Avoid:

- custom document structures per repo
- file/function-centered API nodes instead of endpoint-centered API nodes
- migration or deletion decisions from static scan alone
- mixing external APIs and internal APIs as the same graph edge

Normal development review order:

1. Open the API node for the endpoint being changed.
2. Use `Graph Links` to inspect repo/domain impact scope.
3. Use `App Usage` to inspect API client, repository method, business logic, and screen candidates.
4. Use `Server Provider` to find `tagby-backend` and `tagby-api-2.0` implementation locations.
5. Use `Change Impact` to review affected files.
6. Use `Related APIs` to inspect API counterparts, aliases, or same-flow APIs.

Migration and cleanup work starts from reports:

- migration candidates: `reports/active/migration-review.md`
- cleanup candidates: `reports/active/cleanup-review.md`

Migration review statuses:

- `backend-missing`: a legacy API exists, but no backend counterpart was discovered. Confirm backend implementation or path alias.
- `legacy-not-found`: a backend API exists, but no exact legacy counterpart was discovered. Confirm whether it is a new backend API or a renamed migration.
- `migrated-via-app-wrapper`: the app flow appears to use a backend-backed replacement. Review whether the legacy provider/API client can be removed.
- `exact-path-mapped`: the same normalized endpoint exists in legacy and backend. Check response, auth, and side-effect compatibility.

Cleanup review statuses:

- `declared-only`: an app API declaration exists, but no usage was discovered. Confirm app/web/admin/external usage before deletion.
- `provider-only`: a provider route exists, but no app usage was discovered. Confirm whether another client still calls it.
- `app-provider-missing`: the app calls an API, but no provider was matched. Check scanner miss, external API, or path alias first.

## Reports

- `reports/active-api-review.md`: APIs with discovered client usage
- `reports/app-provider-missing.md`: clients call an API but no provider was matched
- `reports/migration-review.md`: `tagby-api-2.0` to `tagby-backend` migration review
- `reports/cleanup-review.md`: unused/declaration/provider cleanup candidates
- `reports/deprecated-review.md`: legacy/deprecated-looking APIs
- `reports/provider-inventory.md`: provider route inventory
- `reports/active/*`: active-scope report set created by `--reports-only`
- `reports/review/*`: migration/cleanup review report set created by `--reports-only`

## Generated Content

The harness updates only generated `AUTO` blocks. Human notes are not overwritten.

Key generated sections:

- `AUTO:SUMMARY`
- `AUTO:GRAPH_LINKS`
- `AUTO:APP_USAGE`
- `AUTO:SERVER_PROVIDER`
- `AUTO:CHANGE_IMPACT`
- `AUTO:RELATED_APIS`
- `AUTO:SIDE_EFFECT_WATCH`

API node names intentionally keep the HTTP method and endpoint. File names replace `/` with spaces because `/` cannot be used inside a filename.
