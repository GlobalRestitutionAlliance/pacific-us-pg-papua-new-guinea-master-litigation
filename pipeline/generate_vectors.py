"""Papua New Guinea foundational vectors: catalog items x evidence families.
Counts are computed from the catalog, never hard-coded."""
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.dirname(HERE)
CATALOG = os.path.join(D, "00_Master_Knowledge_Base", "png_oppression_catalog.csv")
OUT = os.path.join(D, ".antigravity", "knowledge", "vector-index")
FAMILIES = ['Academic research and ethnographies', 'Australian archives', 'Corporate filings and annual reports', 'Declassified US records (NARA RG 59/319, CIA CREST)', 'Indonesian and international press', 'Indonesian court records and verdicts', 'Indonesian government records and statements', 'Japanese occupation records', 'Maps, satellite imagery and census data', 'Military records and open-source imagery', 'Missionary and church records', 'NGO and human rights commission reports', 'Netherlands colonial and parliamentary archives', 'Oral histories and community submissions', 'Papua New Guinea archives', 'Presidential papers and FRUS', 'UN documents', 'UN human rights bodies and UPR records', 'UN treaty collection', 'US congressional records']

def esc(s):
    """Escape for double-quoted YAML scalars (house guard: catalog text may contain quotes/backslashes)."""
    return str(s).replace("\\", "\\\\").replace('"', '\\"')

def main():
    items = list(csv.DictReader(open(CATALOG, encoding="utf-8")))
    vectors = []
    for it in items:
        for fam in FAMILIES:
            vectors.append({"item_id": it["item_id"], "period": it["period"], "event": it["event"],
                            "category": it["category"], "evidence_family": fam, "source_anchor": it["source_anchor"]})
    for n, v in enumerate(vectors, 1):
        v["vector_id"] = f"PNG-VEC-{n:04d}"
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT):
        if f.startswith("vectors-") and f.endswith(".yaml"):
            os.remove(os.path.join(OUT, f))
    CHUNK = 100
    for start in range(0, len(vectors), CHUNK):
        chunk = vectors[start:start + CHUNK]
        lo, hi = start + 1, start + len(chunk)
        lines = ["vector_index:", '  scope: "Papua New Guinea foundational vectors (1884-2026)"',
                 f"  total_vectors: {len(chunk)}", f"  index_total: {len(vectors)}",
                 f"  catalog_items: {len(items)}", f"  evidence_families: {len(FAMILIES)}",
                 "  verification_status: PENDING_PRIMARY_SOURCE", "  vectors:"]
        for v in chunk:
            lines += [f'  - vector_id: "{esc(v["vector_id"])}"', f'    item_id: "{esc(v["item_id"])}"',
                      f'    period: "{esc(v["period"])}"', '    subject: "Papua New Guinea"',
                      f'    category: "{esc(v["category"])}"', f'    event: "{esc(v["event"])}"',
                      f'    evidence_family: "{esc(v["evidence_family"])}"', f'    source_anchor: "{esc(v["source_anchor"])}"',
                      "    status: RESEARCH_QUEUE", "    verification: PENDING_PRIMARY_SOURCE"]
        open(os.path.join(OUT, f"vectors-{lo:04d}-{hi:04d}.yaml"), "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
    open(os.path.join(OUT, "README.md"), "w", encoding="utf-8", newline="\n").write(
        "# Vector Index\n\n"
        f"- {len(vectors)} research vectors = {len(items)} catalogued items x {len(FAMILIES)} evidence families.\n"
        "- Replaces the prior index, which contained Nicaraguan content mislabeled as Papua New Guinea (NIC-VEC ids, 1854-1856 events).\n"
        "- Count is computed, never hard-coded.\n"
        "- Every entry is `RESEARCH_QUEUE` / `PENDING_PRIMARY_SOURCE`: a research target, not evidence.\n")
    print(f"vectors={len(vectors)} items={len(items)} families={len(FAMILIES)}")

if __name__ == "__main__":
    main()
