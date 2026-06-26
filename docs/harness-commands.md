# Harness Commands

Run commands from the repository root:

```bash
cd /Users/hwangjeongho/Documents/tagby-api-knowledge-graph
```

## Check

Check that compact active graph nodes exist.

```bash
python3 tools/api_graph_harness/api_graph_harness.py check --scope active --node-mode compact
```

JSON output:

```bash
python3 tools/api_graph_harness/api_graph_harness.py check --scope active --node-mode compact --json
```

## Scan

Inspect active API facts without writing files.

```bash
python3 tools/api_graph_harness/api_graph_harness.py scan --scope active --json
```

Inspect one API:

```bash
python3 tools/api_graph_harness/api_graph_harness.py scan --api /campaign/summary/inf --method GET --json
```

## Preflight

Run before API-related code changes.

```bash
python3 tools/api_graph_harness/api_graph_harness.py preflight --api /campaign/summary/inf --method GET
```

## Reports Only

Refresh reports without updating graph nodes.

```bash
python3 tools/api_graph_harness/api_graph_harness.py write --scope active --reports-only --approved-by <name>
```

Review:

```text
api-knowledge-graph/reports/active/migration-review.md
api-knowledge-graph/reports/active/cleanup-review.md
api-knowledge-graph/reports/active/app-provider-missing.md
```

## Compact Graph Write

Refresh API, repo, and domain nodes.

```bash
python3 tools/api_graph_harness/api_graph_harness.py write --scope active --node-mode compact --approved-by <name>
```

This writes:

- `api-knowledge-graph/apis/*`
- `api-knowledge-graph/repos/*`
- `api-knowledge-graph/domains/*`
- `api-knowledge-graph/reports/active/*`

## Tests

```bash
python3 -m unittest discover -s tools/api_graph_harness/tests
```

## Config

Default config:

```text
api_graph_config.json
```

Override config path:

```bash
python3 tools/api_graph_harness/api_graph_harness.py scan --scope active --config ./api_graph_config.json --json
```

## Recommended Update Sequence

```bash
python3 -m unittest discover -s tools/api_graph_harness/tests
python3 tools/api_graph_harness/api_graph_harness.py write --scope active --reports-only --approved-by <name>
python3 tools/api_graph_harness/api_graph_harness.py write --scope active --node-mode compact --approved-by <name>
python3 tools/api_graph_harness/api_graph_harness.py check --scope active --node-mode compact
git status --short
```
