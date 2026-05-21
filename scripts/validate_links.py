"""Validate expected GitHub links are present in portfolio docs."""

from pathlib import Path

EXPECTED_URLS = [
    "https://github.com/mohilamin/autonomous-data-platform-runtime",
    "https://github.com/mohilamin/global-identity-resolution-event-graph",
    "https://github.com/mohilamin/enterprise-data-platform-command-center",
    "https://github.com/mohilamin/ai-data-governance-gateway",
    "https://github.com/mohilamin/data-pipeline-reliability-incident-lab",
    "https://github.com/mohilamin/semantic-metrics-trust-layer",
    "https://github.com/mohilamin/enterprise-rag-evaluation-lab",
    "https://github.com/mohilamin/payments-fraud-feature-store-mlops",
    "https://github.com/mohilamin/ai-ready-data-quality-command-center",
]

DOC_PATHS = [Path("README.md"), *Path("docs").glob("*.md")]


def main() -> None:
    """Scan local Markdown files for all expected GitHub URLs."""
    text = "\n".join(path.read_text(encoding="utf-8") for path in DOC_PATHS if path.exists())
    missing = [url for url in EXPECTED_URLS if url not in text]
    if missing:
        raise SystemExit("Missing expected links:\n" + "\n".join(missing))
    print(f"Link validation passed: {len(EXPECTED_URLS)} expected project links found.")


if __name__ == "__main__":
    main()

