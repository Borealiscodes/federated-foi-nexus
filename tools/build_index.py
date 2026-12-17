#!/usr/bin/env python3
"""
tools/build_index.py
Zero-dependency Python stdlib compiler for federated-foi-nexus.
Compiles manifests/*.json and transcripts/* into a local SQLite FTS5 database
with packed 64-bit integer bitmasks (u64) for O(N) offline filtering.

License: MIT
Author: Borealis Serenity Hedling (ORCID: 0009-0004-7968-5707)
"""

import argparse
import hashlib
import json
import sqlite3
from pathlib import Path

# --- u64 Bitmask Definitions ---
STANDING_BITS = {
    "open_universal": 1 << 0,
    "residency_or_citizenship_gated": 1 << 1,
    "eu_gdpr_article_15": 1 << 2,
    "proactive_disclosure_only": 1 << 3,
}

STATUS_BITS = {
    "drafted": 1 << 4,
    "filed": 1 << 5,
    "constructive_denial": 1 << 6,
    "exempted_withheld": 1 << 7,
    "appealed": 1 << 8,
    "partially_disclosed": 1 << 9,
    "disclosed": 1 << 10,
    "unestablished_gap": 1 << 11,
}

HR_NEXUS_BITS = {
    "UN_HRC_RES_9_11_RIGHT_TO_TRUTH": 1 << 16,
    "UNCAT_ART_12_14_INVESTIGATION_REDRESS": 1 << 17,
    "UNGA_RES_53_144_HRD_DECLARATION": 1 << 18,
    "GDPR_ART_15_ACCESS_RIGHT": 1 << 19,
}

EXEMPTION_BITS = {
    "none": 1 << 24,
    "national_security": 1 << 25,
    "deliberative_process": 1 << 26,
    "corporate_trade_secret": 1 << 27,
    "personal_privacy": 1 << 28,
    "law_enforcement_or_judicial": 1 << 29,
    "sovereign_immunity_refusal": 1 << 30,
    "lack_of_standing": 1 << 31,
}


def compute_bitmask(manifest: dict) -> int:
    """Pack standing tier, disposition status, HR nexus, and exemptions into a u64."""
    mask = 0
    mask |= STANDING_BITS.get(manifest.get("standing_tier", ""), 0)
    mask |= STATUS_BITS.get(manifest.get("status", ""), 0)
    for hr in manifest.get("human_rights_nexus", []):
        mask |= HR_NEXUS_BITS.get(hr, 0)
    for ex in manifest.get("exemptions_invoked", []):
        mask |= EXEMPTION_BITS.get(ex, 0)
    return mask & 0xFFFFFFFFFFFFFFFF


def sha256_file(path: Path) -> str:
    if not path.is_file():
        return "UNESTABLISHED"
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def build_database(repo_root: Path, db_path: Path) -> int:
    if db_path.exists():
        db_path.unlink()

    conn = sqlite3.connect(str(db_path))
    cur = conn.cursor()

    cur.executescript(
        """
        CREATE TABLE records (
            manifest_id TEXT PRIMARY KEY,
            jurisdiction_iso TEXT NOT NULL,
            agency TEXT NOT NULL,
            statute_name TEXT NOT NULL,
            statute_citation TEXT NOT NULL,
            standing_tier TEXT NOT NULL,
            status TEXT NOT NULL,
            bitmask_u64 INTEGER NOT NULL,
            mirror_links TEXT NOT NULL,
            transcript_sha256 TEXT NOT NULL,
            notes TEXT NOT NULL
        );

        CREATE TABLE mirror_edges (
            source_id TEXT NOT NULL,
            target_id TEXT NOT NULL,
            PRIMARY KEY (source_id, target_id)
        );

        CREATE VIRTUAL TABLE records_fts USING fts5(
            manifest_id,
            jurisdiction_iso,
            agency,
            statute_name,
            notes,
            transcript_text,
            tokenize='porter unicode61'
        );
        """
    )

    manifests_dir = repo_root / "manifests"
    count = 0

    for m_path in sorted(manifests_dir.rglob("*.json")):
        if m_path.name == "schema.json":
            continue
        data = json.loads(m_path.read_text(encoding="utf-8"))
        mid = data["manifest_id"]
        iso = data["jurisdiction_iso"]
        agency = data["agency"]
        statute = data["statute"]
        standing = data["standing_tier"]
        status = data["status"]
        bitmask = compute_bitmask(data)
        mirrors = data.get("mirror_links", [])
        notes = data.get("notes", "")

        rel_transcript = data.get("artifacts", {}).get("transcript_path", "")
        t_path = (repo_root / rel_transcript) if rel_transcript else Path()
        transcript_text = (
            t_path.read_text(encoding="utf-8", errors="replace")
            if rel_transcript and t_path.is_file()
            else ""
        )
        t_hash = sha256_file(t_path) if rel_transcript else "UNESTABLISHED"

        cur.execute(
            """
            INSERT INTO records VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                mid,
                iso,
                agency,
                statute["name"],
                statute["citation"],
                standing,
                status,
                bitmask,
                json.dumps(mirrors),
                t_hash,
                notes,
            ),
        )

        for target in mirrors:
            cur.execute(
                "INSERT OR IGNORE INTO mirror_edges VALUES (?, ?)", (mid, target)
            )

        cur.execute(
            "INSERT INTO records_fts VALUES (?, ?, ?, ?, ?, ?)",
            (mid, iso, agency, statute["name"], notes, transcript_text),
        )
        count += 1

    conn.commit()
    conn.close()
    return count


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Compile federated-foi-nexus manifests into SQLite FTS5 + u64 bitmasks."
    )
    parser.add_argument("--root", default=".", help="Repository root path")
    parser.add_argument("--out", default="foi_omnibus.db", help="Output SQLite DB path")
    parser.add_argument("--query", default="", help="Optional FTS5 search query to test")
    args = parser.parse_args()

    repo_root = Path(args.root).resolve()
    db_path = Path(args.out).resolve()
    total = build_database(repo_root, db_path)
    print(f"[OK] Compiled {total} manifest(s) into {db_path.name} (0 external deps).")

    if args.query:
        conn = sqlite3.connect(str(db_path))
        rows = conn.execute(
            "SELECT manifest_id, jurisdiction_iso, agency, snippet(records_fts, 4, '[', ']', '...', 12) "
            "FROM records_fts WHERE records_fts MATCH ?",
            (args.query,),
        ).fetchall()
        conn.close()
        for r in rows:
            print(f"  -> {r[0]} ({r[1]}) | {r[2]}: {r[3]}")


if __name__ == "__main__":
    main()
