# Agents Documentation

Based on the knowledge graph community structure (345 communities, 7708 nodes), the agent system in deepeval is organized around the following key areas:

## Core Agent Communities (from graph analysis)

| Community | Title | Node Count | Focus |
|-----------|-------|------------|-------|
| 0 | Metric Templates and Eval Mode | 150 | Metric templates, evaluation modes |
| 1 | Classifier Foundations | 148 | Classifier base, execution flow |
| 2 | Shared Runtime Dependencies | 133 | Shared deps, runtime environment |
| 3 | Classifier Execution | 99 | Classifier running, inference |
| 4 | Benchmark and CLI Utilities | 97 | Benchmark suites, CLI tools |
| 5 | CLI LLM Providers | 97 | LLM provider configuration, integration |
| 6 | Agent Framework Tracing | 96 | Tracing, span management, tool calls |
| 7 | Benchmark Suite | 86 | Benchmark definitions, results |
| 8 | Faithfulness and Summarization Metrics | 85 | Faithfulness scores, summarization |
| 9 | JEV Eval Questions | 77 | JEV questions, evaluation queries |

## Agent Types

- **Metric Evaluators**: Metric templates (Community 0) that compute evaluation scores
- **Classifier Agents**: Core classification logic (Community 1) with runtime deps (Community 2)
- **Benchmark Agents**: Run benchmark suites (Community 7) and collect results
- **Tracing Agents**: Manage tool call spans and outcomes (Community 6)
- **LLM Provider Agents**: Configure and integrate LLM providers (Community 5)

## Key Data Flows

1. **Evaluation Pipeline**: Metric templates → Classifier execution → Result aggregation
2. **LLM Integration**: Provider configuration → Span tracing → Outcome recording
3. **Benchmark Orchestration**: Suite runner → Individual test execution → Metric computation

## Agent Directories (code locations)

- `deepeval/agents/` - Agent implementations
- `deepeval/model_providers/` - LLM provider integrations
- `deepeval/eval_suite/` - Benchmark suite definitions

## Community Bridge Nodes

The graph shows cross-community connections particularly between:
- Community 1 (Classifier Foundations) ↔ Community 2 (Shared Runtime)
- Community 5 (CLI LLM Providers) ↔ Community 6 (Agent Framework Tracing)
- Community 0 (Metric Templates) ↔ Community 8 (Faithfulness Metrics)

These bridge nodes represent integration points worth examining when extending the agent system.