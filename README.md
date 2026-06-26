# Tagby API Knowledge Graph Repo

This repository contains the Obsidian API knowledge graph and the harness that regenerates it from Tagby source repositories.

## Layout

- `api-knowledge-graph/`: Obsidian vault and generated API graph notes
- `tools/api_graph_harness/`: scanner, writer, reports, and tests
- `api_graph_config.json`: local repo path configuration
- `AGENTS.md`: agent workflow rules for API graph usage

## Expected Workspace

By default this repo expects the service repositories to live next to it like this:

```text
Documents/
  tagby/
    tagby-app-2.0/
    tagby-api-2.0/
    tagby-backend/
  tagby-api-knowledge-graph/
    api-knowledge-graph/
    tools/api_graph_harness/
    api_graph_config.json
```

If your local paths differ, edit `api_graph_config.json`.

## Commands

```bash
python3 tools/api_graph_harness/api_graph_harness.py check --scope active --node-mode compact
python3 tools/api_graph_harness/api_graph_harness.py write --scope active --reports-only --approved-by <name>
python3 tools/api_graph_harness/api_graph_harness.py write --scope active --node-mode compact --approved-by <name>
python3 -m unittest discover -s tools/api_graph_harness/tests
```

Open `api-knowledge-graph/` as the Obsidian vault.

Recommended compact graph filter:

```text
path:apis OR path:repos OR path:domains
```

## Operating Guides

- [Obsidian setup - Korean](docs/obsidian-setup.ko.md)
- [Obsidian setup - English](docs/obsidian-setup.en.md)
- [Agent workflow - Korean](docs/agent-workflow.ko.md)
- [Agent workflow - English](docs/agent-workflow.en.md)
- [Plugin policy](docs/plugin-policy.md)
- [Harness commands](docs/harness-commands.md)

## Adding Repositories

Add new repository paths to `api_graph_config.json`, then extend the harness scanner so the new repo emits the same endpoint-centered facts:

- client usage: method, endpoint, API client, service/repository caller, screen/page/job entrypoint
- provider route: method, route, handler/controller, source file, auth/permission hint

Keep API nodes endpoint-centered and connect new repositories through `repos/<repo-name>`.
