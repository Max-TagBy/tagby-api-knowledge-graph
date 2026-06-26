# Obsidian 설정 가이드

## 목적

이 vault는 사람이 직접 문서를 계속 쓰는 공간이라기보다, 하네스가 코드에서 생성한 API 지식 그래프를 Obsidian으로 검수하는 공간입니다.

기본 사용 목적:

- API 변경 전 영향 범위 확인
- repo/domain 기준 API 클러스터 탐색
- app 사용처와 backend/legacy provider 위치 확인
- migration/cleanup 후보 검수
- agent가 작업 전에 읽어야 할 API 문서 제공

## Vault 열기

Obsidian에서 아래 폴더를 vault로 엽니다.

```text
tagby-api-knowledge-graph/api-knowledge-graph
```

parent repo 전체가 아니라 `api-knowledge-graph/` 폴더를 vault로 여는 것을 권장합니다.

## 기본 Graph View

compact graph를 볼 때는 아래 필터를 사용합니다.

```text
path:apis OR path:repos OR path:domains
```

권장 해석:

- `apis`: endpoint 단위 API 노드
- `repos`: 프로젝트 허브 노드
- `domains`: endpoint domain 허브 노드
- `reports`: 검수 테이블

API 하나의 영향 범위를 볼 때는 Global Graph보다 Local Graph depth 2가 더 유용합니다.

## 추천 플러그인

최소 설치:

- Local REST API: agent/스크립트가 vault를 읽고 쓸 때
- Obsidian Git: Obsidian 안에서 pull/commit/push할 때
- Omnisearch: API path, handler, screen 이름을 빠르게 찾을 때

대시보드/메타데이터 고도화 시 추가:

- Dataview: frontmatter 기반 API 목록, 상태별 테이블, cleanup 후보 대시보드
- Metadata Menu: 사람이 properties를 수정할 때 값 실수를 줄일 때

선택:

- Advanced URI: CLI 결과에서 Obsidian 특정 노트를 바로 열고 싶을 때

주의:

- Linter는 generated markdown을 바꿀 수 있으므로 기본 비추천입니다.
- Templater/QuickAdd는 사람이 새 노트를 많이 만들 때 유용하지만, 현재 API 노드는 하네스가 생성하므로 우선순위가 낮습니다.

## Graph 색상 그룹

추천 그룹:

```text
path:apis
path:repos
path:domains
path:reports
tag:#state/active-backend
tag:#state/active-legacy
tag:#state/active-mixed
tag:#state/provider-only
```

상태별 색상은 frontmatter `tags`에서 가져옵니다.

## Dataview/Bases 사용

API 노드는 frontmatter를 포함합니다.

```yaml
type: api
method: GET
path: /campaign/summary/inf
state: active-backend
domain: campaign
repos:
  - tagby-app-2.0
  - tagby-backend
```

Dataview 예시:

```dataview
TABLE method, path, state, domain, repos
FROM "apis"
WHERE type = "api"
SORT domain ASC, path ASC
```

cleanup 후보:

```dataview
TABLE method, path, state, cleanup_status, repos
FROM "apis"
WHERE cleanup_status = "cleanup-review"
SORT domain ASC, path ASC
```

## 갱신 절차

```bash
python3 tools/api_graph_harness/api_graph_harness.py write --scope active --reports-only --approved-by <name>
python3 tools/api_graph_harness/api_graph_harness.py write --scope active --node-mode compact --approved-by <name>
python3 tools/api_graph_harness/api_graph_harness.py check --scope active --node-mode compact
```

Obsidian에서 그래프가 즉시 갱신되지 않으면 Command Palette에서 `Reload app without saving`을 실행합니다.
