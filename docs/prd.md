# Product Requirements Document

## Product: deepeval - LLM Evaluation Platform

### Vision
Provide a comprehensive framework for evaluating LLM applications with metrics, agents, and benchmark suites, enabling developers to assess quality, safety, and reliability.

### Core Features (derived from graph community structure)

#### 1. Metric Evaluation (Community 0: Metric Templates and Eval Mode, 150 nodes)
- **Template Library**: Pre-built metric templates for common LLM evaluation tasks
- **Eval Modes**: Support for batch, streaming, and online evaluation modes
- **Metric Types**: Faithfulness, answer relevance, correctness, similarity metrics

#### 2. Agent Framework (Community 6: Agent Framework Tracing, 96 nodes)
- **Tool Call Management**: Span-based tracking of tool calls and outcomes
- **Human-in-the-Loop**: Integration points for human approval workflows
- **Result Aggregation**: Consolidate agent results across multiple runs

#### 3. LLM Provider Integration (Community 5: CLI LLM Providers, 97 nodes)
- **Provider Matrix**: Support for OpenAI, Anthropic, Cohere, Gemini, local LLMs
- **Configuration**: Centralized provider settings and credentials
- **Fallback Handling**: Automatic failover and fallback chains

#### 4. Benchmark Suites (Community 7: Benchmark Suite, 86 nodes)
- **Pre-defined Suites**: HELM, MMLU, custom benchmark definitions
- **Result Comparison**: Side-by-side model comparison across metrics
- **Automated Runs**: Scheduling and automated execution

#### 5. Classifier Engine (Community 1: Classifier Foundations, 148 nodes)
- **Base Classifier**: Core classification logic for evaluation tasks
- **Execution Flow**: Step-by-step inference pipeline
- **Dependency Management**: Runtime dependencies and environment setup

### Non-Goals (out of scope for v1)
- Native model training capabilities
- Real-time LLM serving
- Multi-modal evaluation (images/video only via extracts)

### Success Metrics
- 7708 graph nodes → comprehensive coverage
- 345 communities → modular feature organization
- Zero-blocking: all core evaluation flows functional without API keys for code extraction