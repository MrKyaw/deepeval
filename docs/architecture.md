# Architecture Documentation

Based on the knowledge graph analysis (7708 nodes, 21655 edges, 345 communities), the deepeval system architecture is organized around the following key components and data flows.

## High-Level Architecture

```
+---------------------+        +----------------------+        +---------------------+
|   User & CLI Layer  | <----> |  Evaluation Engine   | <----> |  LLM Provider Layer  |
+---------------------+        +----------------------+        +---------------------+
         |                           |                                    |
         |                           |                                    |
         v                           v                                    v
+---------------------+        +----------------------+        +---------------------+
|  Metric Templates   |        |  Classifier Engine   |        |  Provider Wrappers  |
|  (Community 0)     |        |  (Community 1)       |        |  (Community 5)      |
+---------------------+        +----------------------+        +---------------------+

+---------------------+        +----------------------+        +---------------------+
|  Benchmark Suites   |        |  Tracing & Spans     |        |  Auth & Credentials |
|  (Community 7)     |        |  (Community 6)       |        |  (Community 2)      |
+---------------------+        +----------------------+        +---------------------+

+---------------------+
|  Result Storage     |
|  (Community 8)      |
+---------------------+
```

## Component Details

### 1. Metric Templates (Community 0: 150 nodes)
- **Purpose**: Pre-built evaluation metrics for LLM outputs
- **Location**: `deepeval/metrics/`
- **Key Metrics**: Faithfulness, answer relevance, context precision/recall, correctness
- **Architecture**: Template pattern with pluggable computation strategies

### 2. Classifier Engine (Community 1: 148 nodes)
- **Purpose**: Core classification and evaluation logic
- **Location**: `deepeval/classifiers/`
- **Components**:
  - Base classifier class with inference pipeline
  - Dependency management for runtime environment
  - Result aggregation and scoring

### 3. Benchmark Suites (Community 7: 86 nodes)
- **Purpose**: Structured benchmark definitions and execution
- **Location**: `deepeval/eval_suite/`
- **Features**:
  - Pre-defined suites (HELM, MMLU-style)
  - Automated run scheduling
  - Result comparison across models

### 4. Agent Framework Tracing (Community 6: 96 nodes)
- **Purpose**: Span-based tracking of tool calls and LLM interactions
- **Location**: `deepeval/tracing/`
- **Features**:
  - Automatic span creation for tool calls
  - Outcome tracking (success/failure/timeout)
  - Integration with metric computation

### 5. LLM Provider Integration (Community 5: 97+ nodes)
- **Purpose**: Unified interface to multiple LLM providers
- **Location**: `deepeval/model_providers/`
- **Supported Providers**: OpenAI, Anthropic, Cohere, Gemini, local/vLLM
- **Features**:
  - Centralized configuration
  - Fallback and failover chains
  - Credential management

### 6. Shared Runtime (Community 2: 133 nodes)
- **Purpose**: Common dependencies and environment setup
- **Location**: `deepeval/runtime/`
- **Components**:
  - Environment configuration
  - Dependency version management
  - CLI tooling

### 7. Result Storage (Community 8)
- **Purpose**: Persistent storage of evaluation results
- **Features**:
  - JSON/DB storage options
  - Result comparison over time
  - Historical trend analysis

## Data Flow Architecture

### Evaluation Pipeline Flow

1. **Input**: User query + ground truth via CLI or API
2. **Provider Layer**: LLM Wrapper (Community 5) fetches response
3. **Tracing**: Span creation (Community 6) records tool calls
4. **Metric Computation**: Metric templates (Community 0) evaluate response
5. **Classifier**: Core logic (Community 1) validates/filters results
6. **Benchmark**: Suite runner (Community 7) orchestrates multiple evaluations
7. **Storage**: Results persisted (Community 8) for comparison
8. **Output**: CLI report or API response

### Key Integration Points (Graph Bridges)

The graph reveals these critical integration points:

- **Community 1 ↔ Community 2**: Classifier foundational skills ↔ Runtime dependencies
  - *Impact*: Classifier execution requires specific environment setup
  
- **Community 5 ↔ Community 6**: LLM providers ↔ Agent framework tracing
  - *Impact*: All LLM calls are automatically traced for metric computation
  
- **Community 0 ↔ Community 8**: Metric templates ↔ Result storage
  - *Impact*: Evaluation metrics directly write to storage layer

- **Community 7 ↔ Community 0**: Benchmark suites ↔ Metric templates
  - *Impact*: Benchmark definitions reference specific metric templates

## Deployment Architecture

### Development Mode
- All components run locally
- No external dependencies beyond Python
- Graphify graph built incrementally

### Production Mode
- Provider wrappers connect to external LLM APIs
- Result storage can use PostgreSQL, S3, or local filesystem
- Tracing integrates with observability platforms (Datadog, Honeycomb)

## Extensibility

### Adding New Metrics
1. Create metric class in `deepeval/metrics/`
2. Register in metric template community (Community 0)
3. Run `graphify extract` to update graph
4. Community detection will reorganize if connectivity changes

### Adding New Provider
1. Create provider wrapper in `deepeval/model_providers/`
2. Register in provider community (Community 5)
3. Update credential management (Community 2)
4. Tracing will automatically include provider calls

### Adding New Benchmark Suite
1. Define suite in `deepeval/eval_suite/`
2. Reference metric templates from Community 0
3. Orchestrate via benchmark runner (Community 7)
4. Results auto-store in Community 8

## Graph-Informed Architecture Decisions

The knowledge graph (7708 nodes, 345 communities) directly informed these architecture decisions:

1. **Modular Community Structure**: 345 communities → 345 modular feature boundaries
2. **Bridge Node Awareness**: Cross-community edges → explicit integration points
3. **Token Cost Optimization**: Code-only AST extraction → no API key needed for graph building
4. **Incremental Updates**: `--update` flag → re-extract only changed files
5. **Community-Led Development**: Largest communities (0, 1, 5, 6) → primary development focus areas