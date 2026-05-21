# Mohil Amin — Enterprise AI + Data Platform Engineering Portfolio

I build governed enterprise data and AI platform systems that turn messy data, fragmented signals, and operational risk into trusted, explainable, AI-ready infrastructure.

## Executive Summary

This portfolio is a set of production-style projects focused on the problems large companies face when scaling data and AI systems:

- data quality and AI-readiness
- RAG evaluation and hallucination risk
- fraud feature stores and MLOps
- pipeline reliability and incident response
- semantic metrics governance
- AI data access policy enforcement
- enterprise platform command centers
- autonomous data platform operations
- identity resolution and attribution graphs

These are synthetic, local, reproducible portfolio systems designed to demonstrate architecture, data engineering, governance, reliability, and AI platform thinking. They do not use real sensitive data.

## Portfolio at a Glance

| Project | Core Problem | Key Capabilities | Validation | Repo |
|---|---|---|---|---|
| Autonomous Data Platform Runtime | Human operators cannot triage every data/AI incident at enterprise scale. | Incident triage, root cause prediction, blast radius, remediation, operator briefings | 65 tests passing | [Repo](https://github.com/mohilamin/autonomous-data-platform-runtime) |
| Global Identity Resolution & Attribution Event Graph | Fragmented devices, cookies, sessions, users, payments, and events break attribution and trust. | Identity graph, matching, session stitching, attribution paths, suspicious clusters | 58 tests passing; 300,000 synthetic events; 20,000 identity groups | [Repo](https://github.com/mohilamin/global-identity-resolution-event-graph) |
| Enterprise Data Platform Command Center | Platform health signals are fragmented across tools and teams. | Data product health, governance heatmaps, SLA summaries, cross-system incidents | 61 tests passing | [Repo](https://github.com/mohilamin/enterprise-data-platform-command-center) |
| AI Data Access Governance Gateway | AI agents need safe, policy-aware access to enterprise data. | Policy-as-code, masking, prompt injection detection, audit logs, risk scorecards | 57 tests passing | [Repo](https://github.com/mohilamin/ai-data-governance-gateway) |
| Data Pipeline Reliability & Incident Response Lab | Pipelines fail silently through duplicates, late data, schema drift, and SLA misses. | Failure injection, idempotency, dedupe, watermarking, runbooks, postmortems | 61 tests passing | [Repo](https://github.com/mohilamin/data-pipeline-reliability-incident-lab) |
| Enterprise Metrics Trust Layer + Semantic Governance Platform | Teams define the same KPI differently, causing dashboard and AI-answer conflicts. | Metric contracts, certified metrics, lineage, trust scores, AI readiness | 51 tests passing | [Repo](https://github.com/mohilamin/semantic-metrics-trust-layer) |
| Enterprise RAG Evaluation Lab | RAG systems need measurable quality, citations, freshness, and hallucination controls. | Golden questions, retrieval metrics, answer quality, citations, risk scorecards | 44 tests passing | [Repo](https://github.com/mohilamin/enterprise-rag-evaluation-lab) |
| Payments Fraud Feature Store + MLOps Pipeline | Fraud models need reliable point-in-time features, monitoring, and explainable scoring. | Feature store, model training, scorecards, reason codes, drift monitoring | 61 tests passing | [Repo](https://github.com/mohilamin/payments-fraud-feature-store-mlops) |
| AI-Ready Data Quality Command Center | AI initiatives fail when source data is stale, duplicated, incomplete, or ungoverned. | Data validation, quarantine, trust scores, AI readiness, API, dashboard | 32 tests passing | [Repo](https://github.com/mohilamin/ai-ready-data-quality-command-center) |

## Platform Ecosystem Architecture

```mermaid
flowchart LR
    DQ["AI-Ready Data Quality Command Center"] --> CC["Enterprise Data Platform Command Center"]
    RAG["Enterprise RAG Evaluation Lab"] --> CC
    FRAUD["Payments Fraud Feature Store + MLOps"] --> CC
    REL["Pipeline Reliability Lab"] --> CC
    SEM["Semantic Metrics Trust Layer"] --> CC
    GOV["AI Governance Gateway"] --> CC
    ID["Identity Resolution Graph"] --> CC
    CC --> RUN["Autonomous Data Platform Runtime"]
    RUN --> TRIAGE["Incident Triage"]
    TRIAGE --> ROOT["Root Cause"]
    ROOT --> BLAST["Blast Radius"]
    BLAST --> REM["Remediation"]
    REM --> BRIEF["Executive Briefings"]
```

## Flagship Projects

### 1. Autonomous Data Platform Runtime

Repo: [autonomous-data-platform-runtime](https://github.com/mohilamin/autonomous-data-platform-runtime)

Business problem: Enterprise data and AI platforms produce more incidents, alerts, drift signals, and governance violations than humans can manually triage.

What it proves: Systems-level thinking above observability: incident triage, root cause prediction, blast-radius analysis, governed remediation recommendations, operator actions, and executive briefings.

Validation proof: 65 tests passing.

### 2. Global Identity Resolution & Attribution Event Graph

Repo: [global-identity-resolution-event-graph](https://github.com/mohilamin/global-identity-resolution-event-graph)

Business problem: Consumer platforms need to understand identity across fragmented cookies, devices, sessions, payments, accounts, and behavioral events.

What it proves: Graph thinking, deterministic/probabilistic matching, confidence scoring, attribution paths, suspicious cluster detection, and explainable identity decisions.

Validation proof: 58 tests passing, 300,000 synthetic events, 20,000 identity groups.

### 3. Enterprise Data Platform Command Center

Repo: [enterprise-data-platform-command-center](https://github.com/mohilamin/enterprise-data-platform-command-center)

Business problem: Data quality, reliability, governance, semantic trust, RAG risk, and MLOps health often live in separate tools.

What it proves: Platform-control-plane thinking that normalizes fragmented signals into executive platform intelligence.

Validation proof: 61 tests passing.

### 4. AI Data Access Governance Gateway

Repo: [ai-data-governance-gateway](https://github.com/mohilamin/ai-data-governance-gateway)

Business problem: Enterprises cannot safely connect AI agents to internal data without access policy, masking, prompt-defense, and audit controls.

What it proves: AI data governance engineering: policy-as-code, semantic authorization, masking, blocked requests, incidents, and risk scorecards.

Validation proof: 57 tests passing.

## Skill Areas Demonstrated

**Data Engineering:** synthetic data generation, ingestion, validation, DuckDB warehouses, pipeline orchestration, scorecards, APIs, dashboards.

**AI Platform / AI Governance:** AI readiness, RAG evaluation, hallucination risk, AI access controls, prompt-injection detection, governance risk scoring.

**Reliability / Observability:** SLA monitoring, incident response, runbooks, postmortems, idempotency, deduplication, watermarking.

**Analytics Engineering:** semantic metrics, metric contracts, lineage, trust scoring, metric conflicts.

**MLOps:** feature store, model scorecards, drift monitoring, scoring APIs, reason codes.

**Graph / Identity:** identity graph, entity resolution, attribution paths, suspicious clusters, confidence scoring.

## Role Alignment

| Role | Strongest Supporting Projects |
|---|---|
| Data Engineer | Data Quality Command Center, Pipeline Reliability Lab, Command Center |
| AI Data Engineer | RAG Evaluation Lab, AI Governance Gateway, Autonomous Runtime |
| Data Platform Engineer | Command Center, Autonomous Runtime, Pipeline Reliability Lab |
| MLOps Engineer | Fraud Feature Store + MLOps, Autonomous Runtime, Command Center |
| Analytics Engineer | Semantic Metrics Trust Layer, Data Quality Command Center |
| AI Governance Engineer | AI Governance Gateway, Semantic Metrics Trust Layer, RAG Evaluation Lab |
| Data Reliability Engineer | Pipeline Reliability Lab, Command Center, Autonomous Runtime |
| Fraud / Risk Data Engineer | Fraud Feature Store + MLOps, Identity Resolution Graph |
| AdTech / Identity Data Engineer | Identity Resolution Graph, RAG Evaluation Lab, Command Center |

## Why This Portfolio Is Different

Most portfolios show isolated ETL jobs or dashboards. This portfolio shows systems:

- reliability controls
- governance controls
- AI-readiness controls
- semantic trust
- observability
- platform command center
- autonomous operations
- identity graph infrastructure

The projects are intentionally connected as an enterprise platform ecosystem: source data becomes trusted, pipelines become reliable, metrics become governed, AI access becomes controlled, model/RAG systems become measurable, platform signals become visible, and autonomous operations turn those signals into decisions.

## How to Review This Portfolio

**Recruiter / hiring manager:** start with Autonomous Data Platform Runtime, Enterprise Data Platform Command Center, and AI Data Access Governance Gateway.

**Senior engineer:** start with Data Pipeline Reliability Lab, Global Identity Resolution Graph, and Semantic Metrics Trust Layer.

**AI platform / governance reviewer:** start with AI Data Governance Gateway, Enterprise RAG Evaluation Lab, and Autonomous Data Platform Runtime.

## Project Links

- [Autonomous Data Platform Runtime](https://github.com/mohilamin/autonomous-data-platform-runtime): autonomous incident triage, root cause, blast radius, and remediation.
- [Global Identity Resolution & Attribution Event Graph](https://github.com/mohilamin/global-identity-resolution-event-graph): graph-based identity resolution and attribution.
- [Enterprise Data Platform Command Center](https://github.com/mohilamin/enterprise-data-platform-command-center): unified platform health and governance command center.
- [AI Data Access Governance Gateway](https://github.com/mohilamin/ai-data-governance-gateway): policy enforcement gateway for AI-agent data access.
- [Data Pipeline Reliability & Incident Response Lab](https://github.com/mohilamin/data-pipeline-reliability-incident-lab): production-style pipeline failure simulation and response.
- [Enterprise Metrics Trust Layer + Semantic Governance Platform](https://github.com/mohilamin/semantic-metrics-trust-layer): governed semantic metrics and AI-safe metric access.
- [Enterprise RAG Evaluation Lab](https://github.com/mohilamin/enterprise-rag-evaluation-lab): retrieval quality, citation, freshness, and hallucination-risk evaluation.
- [Payments Fraud Feature Store + MLOps Pipeline](https://github.com/mohilamin/payments-fraud-feature-store-mlops): point-in-time fraud features, scoring, reason codes, and monitoring.
- [AI-Ready Data Quality Command Center](https://github.com/mohilamin/ai-ready-data-quality-command-center): data trust and AI-readiness scoring.

## Known Scope

- synthetic data only
- local systems
- no real sensitive data
- no cloud deployment yet
- built for portfolio demonstration

Future enhancements could integrate Snowflake, Databricks, Kafka, Airflow, dbt, MLflow, OpenLineage, OpenMetadata, DataHub, Unity Catalog, Grafana, PagerDuty, and cloud services.

## Contact / Profile

- LinkedIn: [add link]
- GitHub: https://github.com/mohilamin
- Email: [optional placeholder]

