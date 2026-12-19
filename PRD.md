# PRD: cognitivemirror-jev-agent

> Deep Agent using LangChain + LangGraph with jev-fanout-pilot. One small working experiment.

## 1. Problem

Deep Agents using LangChain/LangGraph produce long tool-using runs but can't reliably self-check. They hallucinate and have no calibrated confidence.

`cognitivemirror-jev-agent` makes it effortless by letting JEV do the reflection for you: mirror the run into text `state`, judge it with one JEV fan-out request.

## 2. Target users

- AI builders aged 18-35 experimenting with LangGraph Deep Agents who want cheap, calibrated evaluation without spending 30 minutes prompt-tuning a judge.

## 3. Core MVP features

- Run an agent query (CLI input, no auth required for MVP):
  `python main.py "Compare jev-1.13.0 vs LLM judge on 3 tasks"`
- LangGraph Deep Agent executes the query and returns: plan, evidence (tool outputs), draft answer (markdown), and one self-critique string
  - Graph: planner -> researcher sub-agents (search + python tools, max 3 parallel) -> synthesizer -> mirror
- JEV fan-out analyzes the mirrored `state` in one request and returns:
  - `grounded` noul (prob like 0.87), one-sentence summary score, and 2 reflective follow-up questions as `choice` + `score`
  - Example questions: `grounded` (noul), `complete` (noul), `strategy: accept/revise` (choice), `depth: shallow/adequate/deep/excellent` (score)
  - JEV response streams as single `TypeSafeModel.decide()` call with per-answer `probabilities` + `confidence`
- Confidence gate auto-retries once if `min_confidence < 0.6` or `grounded < 0.7` or `strategy == revise`
- Run + JEV results are saved to local JSON/SQLite (`runs/` + `runs.jsonl` via plain Python, no ORM for MVP)
- `python main.py --list` lists all past runs with date + grounded prob + strategy
- `python main.py --view <run_id>` shows full state + JEV analysis
- Simple confidence chart: `min_confidence` distribution over last 7 runs (matplotlib ASCII or CLI table)

## 4. Tech stack

- Python 3.10+, LangChain 1.2.4, LangGraph 1.0.7, `typesafe-sdk`, local `deepeval` `TypeSafeModel (jev-latest -> jev-1.13.0)`
- JEV constraints respected: 64k tokens/request, 32k for `state` + longest question, $0.042/Mtok input-only, text-only `state`, English-only MVP
- Executor LLM: `gpt-4o-mini` (JEV is judge-only)

## 5. Out of scope for MVP

- User auth, multiple users, web UI / mobile app, export, notifications, vector DB, fine-tuning JEV, non-English support

---

## Build order (MoodLog-style)

PRD -> Build Agent Graph -> Build JEV Judge -> Integrate Agent to Judge -> Commit to GitHub (`cognitivemirror-jev-agent`) -> Run Demo
