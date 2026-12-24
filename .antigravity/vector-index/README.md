# Legacy vector-index projection path

This directory holds `pacific_vector_index.jsonl`, a flat projection of the
authoritative YAML index at `.antigravity/knowledge/vector-index/`.

**Remediation history (2026-12-24):** this file previously carried 1,805 identical
placeholder lines (`scaffold|verification-required`) - the source of an
inaccurate "1,805-Vector Index" claim (same anti-pattern removed from
`US_WS_SAMOA` per `build_samoa_vectors.py`). It has been replaced with an
honest projection of the 320 real vectors actually present in the YAML
index. The count is computed, never hard-coded. Every entry remains
`RESEARCH_QUEUE` / `PENDING_PRIMARY_SOURCE`: a research target, not evidence.
