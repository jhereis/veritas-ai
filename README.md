# VERITAS AI
### Agentic AI for Intelligent Automation & Operational Risk Intelligence

VERITAS AI is a full-stack intelligent automation platform designed to streamline complex investigative workflows, identify operational anomalies, consolidate evidence, and support human decision-making through Generative AI and Machine Learning.

## Business Problem

Traditional investigative processes often involve fragmented data, repetitive manual validations, inconsistent risk assessments, and time-consuming reporting.

VERITAS AI explores how intelligent automation can address these challenges through a combination of deterministic business rules, unsupervised machine learning, graph analytics, and agentic workflows.

## Core Capabilities

- Automated data validation and evidence consolidation.
- Explainable rule-based risk scoring.
- Multi-stage agent orchestration with LangGraph.
- Generative AI integration with Amazon Bedrock and Claude Haiku 4.5.
- Structured LLM output through Bedrock Tool Use.
- Pydantic-based output validation and deterministic fallback.
- Unsupervised anomaly detection with Isolation Forest.
- Entity relationship analysis with NetworkX.
- Human-in-the-loop exception management.
- Token consumption and workflow performance monitoring.
- Interactive operational dashboard built with React.

## Technology Stack

**Backend:** Python, FastAPI, SQLite, Boto3, Pydantic.

**Frontend:** React, Vite, Recharts, React Markdown, Lucide React.

**Artificial Intelligence:** Amazon Bedrock, Claude Haiku 4.5, LangGraph.

**Machine Learning:** Scikit-learn, Isolation Forest.

**Data & Network Intelligence:** Pandas, NumPy, NetworkX.

**Software Engineering:** Git, GitHub, Pytest, GitHub Actions configuration.

## Demonstration Results

| Metric | Observed result |
|---|---:|
| Synthetic providers analyzed | 120 |
| High-priority cases | 18 |
| Exploratory ML anomalies | 12 |
| Evidence occurrences | 108 |
| Shared address clusters | 5 |
| Linked providers | 10 |
| Workflow latency | 1.09 seconds |
| Workflow throughput | 109.62 records/second |
| LLM token consumption | 1,547 |
| Structured output validation | Passed |

These metrics represent a single demonstration execution and should not be interpreted as production benchmarks.

## Responsible AI

VERITAS AI combines deterministic calculations with constrained LLM output to reduce unsupported claims.

The platform validates model responses against structured schemas and available evidence. Invalid responses trigger a deterministic fallback, preserving workflow continuity.

All investigations require human validation before operational decisions.

## Disclaimer

This project is an independent proof of concept using synthetic data. Risk scores represent review priorities rather than fraud probabilities. The anomaly detection model is exploratory and has not been validated against real-world fraud outcomes.

## Author

Jheniffer Duarte

Data Engineering | Intelligent Automation | Agentic AI | Machine Learning | Full-Stack Development
