"""Generate the portfolio project table."""

PROJECTS = [
    ("Autonomous Data Platform Runtime", "Autonomous incident triage and remediation", "65 tests", "https://github.com/mohilamin/autonomous-data-platform-runtime"),
    ("Global Identity Resolution & Attribution Event Graph", "Identity graph, matching, attribution, suspicious clusters", "58 tests; 300,000 events; 20,000 identities", "https://github.com/mohilamin/global-identity-resolution-event-graph"),
    ("Enterprise Data Platform Command Center", "Unified platform health and governance intelligence", "61 tests", "https://github.com/mohilamin/enterprise-data-platform-command-center"),
    ("AI Data Access Governance Gateway", "Policy enforcement, masking, audit, prompt defense", "57 tests", "https://github.com/mohilamin/ai-data-governance-gateway"),
    ("Data Pipeline Reliability & Incident Response Lab", "Failure injection, reliability evidence, runbooks", "61 tests", "https://github.com/mohilamin/data-pipeline-reliability-incident-lab"),
    ("Enterprise Metrics Trust Layer", "Metric contracts, lineage, trust, AI readiness", "51 tests", "https://github.com/mohilamin/semantic-metrics-trust-layer"),
    ("Enterprise RAG Evaluation Lab", "Retrieval, answer quality, citations, hallucination risk", "44 tests", "https://github.com/mohilamin/enterprise-rag-evaluation-lab"),
    ("Payments Fraud Feature Store + MLOps", "Point-in-time features, model scorecards, drift", "61 tests", "https://github.com/mohilamin/payments-fraud-feature-store-mlops"),
    ("AI-Ready Data Quality Command Center", "Data quality, quarantine, trust score, AI readiness", "32 tests", "https://github.com/mohilamin/ai-ready-data-quality-command-center"),
]


def main() -> None:
    """Print a Markdown project table."""
    print("| Project | Focus | Validation | Repo |")
    print("|---|---|---|---|")
    for name, focus, validation, url in PROJECTS:
        print(f"| {name} | {focus} | {validation} | [Repo]({url}) |")


if __name__ == "__main__":
    main()

