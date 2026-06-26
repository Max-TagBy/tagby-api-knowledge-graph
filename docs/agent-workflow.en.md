# Agent Workflow

## Principle

Agents must read the relevant API node before changing API, route, repository, service, or screen code.

If the API node is missing or the scan result is uncertain, do not invent documentation or delete code.

## Before Work

1. Identify the endpoint being changed.
2. Run preflight.

```bash
python3 tools/api_graph_harness/api_graph_harness.py preflight --api /example/path
```

3. Interpret the result.

- `ready`: read the API node before changing code.
- `missing-node`: a code-backed candidate exists, but graph nodes are missing. Write only after human approval.
- `not-discovered`: the scanner did not find the API. Ask a human owner to confirm endpoint/behavior.

## API Node Review Order

1. `Summary`: current state, provider, usage, confidence
2. `Graph Links`: repo/domain impact scope
3. `App Usage`: app API client, repository method, business logic, screen candidates
4. `Server Provider`: backend/legacy implementation location
5. `Change Impact`: affected files
6. `Related APIs`: counterpart, alias, same-flow API
7. `Side Effect Watch`: pre-change checklist
8. `Human Notes`: human-owned policy, decisions, and warnings

## After Work

If API usage or provider facts changed, regenerate and check the graph.

```bash
python3 tools/api_graph_harness/api_graph_harness.py write --scope active --reports-only --approved-by <name>
python3 tools/api_graph_harness/api_graph_harness.py write --scope active --node-mode compact --approved-by <name>
python3 tools/api_graph_harness/api_graph_harness.py check --scope active --node-mode compact
python3 -m unittest discover -s tools/api_graph_harness/tests
```

## Do Not

- delete APIs from a report row alone
- mark migration complete from static scan alone
- connect external APIs as internal API edges
- manually edit generated `AUTO` blocks
- delete `Human Notes`

## New Repo Expansion

When adding a repo, extend the scanner to collect:

- client repo: method, endpoint, API client, service/repository caller, screen/page/job entrypoint
- provider repo: method, route, handler/controller, source file, auth/permission hint

New facts should merge into existing API nodes. Do not create a repo-specific document model.
