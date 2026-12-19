# Skills Matrix Documentation

Based on the knowledge graph analysis (345 communities, 7708 nodes), the skill coverage across the deepeval codebase is organized as follows:

## Skill Categories by Community

| Community | Skill Category | Node Count | Representative Skills |
|-----------|---------------|------------|----------------------|
| 0 | Metric Templates | 150 | Faithfulness, answer_relevancy, context_precision, context_recall |
| 1 | Classifier Execution | 148 | Binary classifier, multi-class classifier, regression classifier |
| 2 | Runtime & Infra | 133 | Environment setup, dependency management, CLI tools |
| 3 | LLM Integration | 97+ | Provider configs, API key management, fallback chains |
| 4 | Tracing & Spans | 96 | Span creation, outcome tracking, tool call logging |
| 5 | Benchmark Orchestration | 86+ | Suite runner, result comparison, automated scheduling |
| 6 | Data Validation | 77+ | JEV questions, answer validation, correctness checking |
| 7 | Summarization | 85+ | Compression, quality scoring, faithfulness metrics |
| 8 | Evaluation Pipeline | 99+ | End-to-end flow, result aggregation, reporting |
| 9 | CLI Utilities | 97+ | Command-line interfaces, help systems, output formatting |

## Agent Skills Inventory

### Code Extraction Skills (AST-based, no API key needed)
- Python function extraction and signatures
- Class hierarchy detection
- Metric computation pipelines
- Provider wrapper detection

### Semantic Skills (LLM-dependent, with API key)
- Natural language metric descriptions
- Agent behavior summarization
- Community label generation
- Cross-document relationship extraction

### Key Skill Areas Identified from Graph

1. **Metric Skill Nodes** (Community 0): 150 nodes covering various evaluation metrics
2. **Classifier Skill Nodes** (Community 1): 148 nodes for classification tasks
3. **Provider Skill Nodes** (Community 5): 97+ nodes for LLM provider integration
4. **Tracing Skill Nodes** (Community 6): 96 nodes for span/tracking management
5. **Benchmark Skill Nodes** (Community 7): 86 nodes for benchmark orchestration

## Skill Gaps (from graph analysis)

The graph reveals these cross-community bridges that represent skill integration points:

- **Community 1 ↔ Community 2**: Classifier foundational skills need runtime dependency awareness
- **Community 5 ↔ Community 6**: LLM provider skills integrate with tracing/span management
- **Community 0 ↔ Community 8**: Metric templates connect with faithfulness/summarization metrics

## Skill Development Priorities

Based on community connectivity and node density:

1. **Primary**: Metric template expansion (Community 0 - largest at 150 nodes)
2. **Secondary**: Tracing integration (Community 6 - spans across evaluation flows)
3. **Tertiary**: Provider fallback management (Community 5 - critical for production reliability)

## How to Add New Skills

1. Identify the target community from the graph
2. Add skill definition in the appropriate `deepeval/skills/` subdirectory
3. Run `graphify extract` to update the graph
4. Community detection will automatically reorganize if connectivity changes