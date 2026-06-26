# Agent 작업 흐름

## 원칙

Agent는 API, route, repository, service, screen 코드를 바꾸기 전에 관련 API 노드를 먼저 읽어야 합니다.

API 노드가 없거나 scan 결과가 불확실하면 임의로 문서를 만들거나 코드를 삭제하지 않습니다.

## 작업 전

1. 변경하려는 endpoint를 확인합니다.
2. preflight를 실행합니다.

```bash
python3 tools/api_graph_harness/api_graph_harness.py preflight --api /example/path
```

3. 결과를 해석합니다.

- `ready`: API 노드를 읽고 작업합니다.
- `missing-node`: code-backed 후보는 있지만 graph node가 없습니다. 사람 승인 후 write합니다.
- `not-discovered`: scanner가 API를 찾지 못했습니다. 사람에게 endpoint/behavior를 확인합니다.

## API 노드에서 읽을 순서

1. `Summary`: 현재 상태, provider, usage, confidence
2. `Graph Links`: repo/domain 영향 범위
3. `App Usage`: 앱 API client, repository method, business logic, screen 후보
4. `Server Provider`: backend/legacy 구현 위치
5. `Change Impact`: 변경 영향 파일
6. `Related APIs`: counterpart, alias, same-flow API
7. `Side Effect Watch`: 변경 전 체크리스트
8. `Human Notes`: 사람이 남긴 정책/결정/주의사항

## 변경 후

코드 변경으로 API 사용처나 provider가 바뀌었다면 graph를 갱신합니다.

```bash
python3 tools/api_graph_harness/api_graph_harness.py write --scope active --reports-only --approved-by <name>
python3 tools/api_graph_harness/api_graph_harness.py write --scope active --node-mode compact --approved-by <name>
python3 tools/api_graph_harness/api_graph_harness.py check --scope active --node-mode compact
python3 -m unittest discover -s tools/api_graph_harness/tests
```

## 금지

- report row만 보고 API 삭제
- static scan만 보고 migration 완료 판단
- external API를 internal API edge로 연결
- generated `AUTO` block 직접 수정
- `Human Notes` 삭제

## 새 repo 확장

새 repo를 연결할 때 agent는 다음 정보를 수집하도록 scanner를 확장합니다.

- client repo: method, endpoint, API client, service/repository caller, screen/page/job entrypoint
- provider repo: method, route, handler/controller, source file, auth/permission hint

새 facts는 기존 API 노드에 merge되어야 하며, repo별 독자 문서 구조를 만들지 않습니다.
