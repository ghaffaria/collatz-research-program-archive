#!/usr/bin/env python3
"""Build deterministic literature-intake and crosswalk ledgers.

This generator reads only the run-local frozen input tree and project route
metadata. It does not access the network or change mathematical project state.
"""

from __future__ import annotations

import datetime as dt
import hashlib
import json
from pathlib import Path


RUN = Path(__file__).resolve().parents[1]
ROOT = RUN.parents[3]
OUT = RUN / "03_output"
RETRIEVED = "2026-08-13T08:45:39Z"


def sha(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def record(source_id: str, title: str, owner: str, source_type: str,
           status: str, formalization: str, scope: str, date: str,
           rel: str | None, url: str | None, version: str | None,
           license_name: str, claims: list[str], usable: str,
           limits: list[str], reproducibility: str, audit: str) -> dict:
    path = RUN / rel if rel else None
    return {
        "source_id": source_id,
        "title": title,
        "authors_or_owner": owner,
        "source_type": source_type,
        "peer_review_status": status,
        "formalization_status": formalization,
        "machine_checked_scope": scope,
        "publication_or_revision_date": date,
        "retrieval_date": RETRIEVED,
        "local_path": rel,
        "url": url,
        "commit_or_version": version,
        "size_bytes": path.stat().st_size if path else None,
        "sha256": sha(path) if path else None,
        "license": license_name,
        "claimed_results": claims,
        "usable_scope": usable,
        "known_limitations": limits,
        "reproducibility_status": reproducibility,
        "audit_status": audit,
    }


sources = [
    record("SRC-CHANG-V6-PDF", "Exploring Collatz Dynamics with Human-LLM Collaboration",
           "Edward Y. Chang", "arXiv preprint PDF", "not-peer-reviewed-preprint",
           "no proof-assistant formalization identified", "none from PDF alone", "2026-04-22",
           "00_input/local/2603.11066v6.pdf", "https://arxiv.org/abs/2603.11066v6", "v6",
           "arXiv distribution terms; reuse not inferred", ["630 author-described results", "29 paradigms", "explicitly not a Collatz proof"],
           "claim-discovery and scoped local algebra after audit",
           ["multiple P0/P1 claim defects", "about 1014 claimed scripts absent from source bundle"],
           "reproducibility unavailable for unpublished scripts", "independent audits complete; overall incomplete"),
    record("SRC-CHANG-V6-SOURCE", "arXiv source bundle for 2603.11066v6", "Edward Y. Chang",
           "arXiv source archive", "not-peer-reviewed-preprint", "TeX source, not formalization",
           "none", "2026-04-22", "00_input/local/2603.11066v6.tar",
           "https://export.arxiv.org/e-print/2603.11066v6", "v6", "arXiv distribution terms",
           ["one TeX manuscript and figures"], "exact statement/provenance audit",
           ["no supporting scripts in bundle"], "source bytes frozen", "inventory verified"),
    record("SRC-USER-GUIDE", "User-supplied Collatz literature report", "user", "discovery guide",
           "not-applicable", "not-applicable", "none", "2026-08-13",
           "00_input/local/user-source-guide.txt", None, None, "user-provided",
           ["source leads and comparison suggestions"], "navigation only",
           ["not independent evidence"], "hash-pinned", "claim-by-claim re-sourcing required"),
    record("SRC-CC-HOME", "Collatz Challenge live index", "Collatz Challenge", "official live webpage",
           "not a publication", "project formalization index", "site reports formalization workflow status",
           "2026-08-13 snapshot", "00_input/web/ccchallenge-home.html", "https://ccchallenge.org/", "live snapshot",
           "site terms not determined", ["1/367 formalized", "4 being formalized", "6 ready to audit", "0 being audited", "375 literature entries"],
           "dated status snapshot", ["counts are time-sensitive", "site acceptance is not automatic theorem truth"],
           "HTML snapshot frozen", "status/provenance checked"),
    record("SRC-CC-METHOD", "Collatz Challenge method", "Collatz Challenge", "official methodology webpage",
           "not a publication", "describes Lean formalization and separate audit", "workflow only",
           "2026-08-13 snapshot", "00_input/web/ccchallenge-method.html", "https://ccchallenge.org/method", "live snapshot",
           "site terms not determined", ["formalization then independent audit then acceptance"], "governance prior art",
           ["workflow does not validate any particular claim by itself"], "HTML snapshot frozen", "method checked"),
    record("SRC-TULI-REPO", "tuliomarchetto/collatz", "Tulio Marchetto", "Git repository",
           "repository not peer review", "Lean artifact included", "narrow modular/residue obstruction",
           "2026-07-18 commit", "00_input/repo-pins/tuliomarchetto-README.md", "https://github.com/tuliomarchetto/collatz",
           "0fbb610e524101d1ad9ab413b61b223e57636e5c", "MIT",
           ["Python computational lab", "Lean CollatzObstruction artifact"], "local no-go and reproducibility evidence",
           ["exact Lean 4.24.0 unavailable", "default build excludes Modular.lean Real/log theorem"],
           "Python replay complete; exact-pin Lean replay failed", "independent code/Lean audit complete"),
    record("SRC-BARINA-PAPER", "Improved verification limit for the convergence of the Collatz conjecture",
           "David Barina", "journal article PDF", "peer-reviewed-journal-article",
           "not proof-assistant formalization", "published finite computation n < 2^71", "2025-05-02",
           "00_input/primary-pdfs/barina-2025-2pow71.pdf", "https://link.springer.com/article/10.1007/s11227-025-07337-0",
           "version of record", "CC BY 4.0", ["finite verification below 2^71"],
           "finite empirical boundary only", ["not universal", "full computation not locally replayed"],
           "published method/code inspected; full run not independently replayed", "certificate verdict reproducibility-failure for full claim"),
    record("SRC-BARINA-CODE", "xbarin02/collatz", "David Barina", "Git repository",
           "repository supporting a peer-reviewed finite result", "not formalization", "finite verifier implementation",
           "2026-08-10 commit", "00_input/repo-pins/xbarin02-README.md", "https://github.com/xbarin02/collatz",
           "326638d25c11f5849e9a7dc029f68fcf65afef79 (paper-cited 53c2a0608075d6fe3f10cc6eeeaf50e400c86338)",
           "MIT", ["CPU/GPU distributed finite verification code"], "implementation/reproduction analysis",
           ["upstream drift after cited commit", "missing full completion maps and external sieve pin"],
           "small blocks replayed only", "independent code audit complete"),
    record("SRC-TAO", "Almost all orbits of the Collatz map attain almost bounded values", "Terence Tao",
           "author/arXiv paper", "peer-reviewed status not asserted by this packet", "not formalization", "logarithmic-density almost-all theorem",
           "2019", "00_input/primary-pdfs/tao-1909.03562.pdf", "https://arxiv.org/abs/1909.03562", "arXiv source",
           "source terms", ["almost all in logarithmic density attain almost bounded values"], "distributional prior art",
           ["not universal convergence"], "primary PDF frozen", "scope checked"),
    record("SRC-TERRAS", "A stopping time problem on the positive integers", "Riho Terras", "journal paper",
           "peer-reviewed historical journal article", "not formalization", "natural-density stopping-time result", "1976",
           "00_input/primary-pdfs/terras-1976.pdf", "https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/30/3/100573/a-stopping-time-problem-on-the-positive-integers",
           "official PDF", "publisher terms", ["density-one finite stopping-time result"], "distributional prior art",
           ["not universal convergence"], "primary PDF frozen", "scope checked"),
    record("SRC-LAURENT", "Linear forms in two logarithms and interpolation determinants II", "Michel Laurent",
           "journal paper", "peer-reviewed journal article", "not formalization", "linear-form lower bounds with hypotheses", "2008",
           "00_input/primary-pdfs/laurent-2008.pdf", "https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/133/4/82485/linear-forms-in-two-logarithms-and-interpolation-determinants-ii",
           "official PDF", "publisher terms", ["explicit lower bounds; table includes 25.2 for one parameter choice"],
           "potential imported bound after exact specialization", ["Chang omits citation and hypotheses/specialization"],
           "primary source frozen; Chang bridge not reproduced", "independent arithmetic audit incomplete"),
    record("SRC-LAGARIAS", "The 3x+1 problem and its generalizations", "Jeffrey C. Lagarias", "historical survey page",
           "peer-reviewed survey provenance", "not formalization", "survey only", "1985",
           "00_input/web/lagarias-1985.html", "https://cecas.clemson.edu/~rsimms/neural/lagarias.html", "web snapshot",
           "publisher/author terms", ["historical map and literature survey"], "terminology/prior-art context",
           ["not a proof and not source for Chang-specific bridges"], "snapshot frozen", "bibliographic context only"),
]


paradigms = [
    "Transfer-operator spectral analysis", "Affine Fractional Identity", "2-adic Mahler series",
    "Measure rigidity", "Carry propagation / bit mixing", "Automata-theoretic complexity",
    "S-unit / Subspace theorem", "Baker / irrationality measure", "Renewal theory", "Martingale",
    "Modular sieve / finite extinction", "Boolean Fourier analysis", "Tao amplification",
    "Borel-Cantelli", "Compactness in Z_2", "2-adic potential theory", "Orbit coalescence",
    "Digit sum / Hamming weight", "Ising / spin-chain entropy", "Expander sieve rigidity",
    "Fractional-part cancellation", "p-adic Mahler interpolation / Strassmann",
    "Iwasawa / cyclotomic tower", "Height descent", "Coalescence / orbit merging",
    "Cascade algebra / BF staircase", "CRT hierarchy / exponential sum", "Lattice reduction / LLL",
    "Discrete logarithm obstruction",
]

route_names = {
    "r01": "uniform family / periodic-aperiodic image split",
    "r02": "primitive-charge decomposition",
    "r03": "primitive cancellation matching",
    "r04": "primitive lattice excursion",
    "r05": "cyclic-cut resultant",
    "r06": "local prime gap/order",
    "r07": "global gap-prime incidence",
    "r08": "prime-cancellation dependency forest (invalid historical identity)",
    "r09": "identity-validated r08 replay",
    "r10": "cut-capacity deficit", "r11": "pairing/parity obstruction",
    "r12": "cross-prime reciprocity", "r13": "S-unit support escape",
    "r14": "Archimedean/local height", "r15": "WQO embedding",
    "r16": "ultraproduct compactness", "r17": "Frey/Galois rigidity",
    "r18": "noncommutative growth", "r19": "residue-sheaf gluing",
    "r20": "transfer operator / spectral gap", "r21": "semialgebraic SOS",
    "r22": "additive energy / Freiman", "r23": "rotation code (author error; superseded)",
    "r23v2": "corrected rotation-code reexecution", "r24": "p-adic interpolation zero count",
}

crosswalk = []
for rid, name in route_names.items():
    match = {
        "r13": "Paradigm 7", "r14": "Paradigms 8/24", "r15": "formal-language/compactness family",
        "r16": "Paradigm 15", "r17": "not directly comparable", "r18": "expander/growth family",
        "r19": "local-global/CRT family", "r20": "Paradigm 1", "r21": "finite algebraic certificate family",
        "r22": "additive-combinatorial family", "r24": "Paradigm 22",
    }.get(rid, "Chang obstruction families")
    status = "invalid-historical" if rid == "r08" else ("superseded-author-error" if rid == "r23" else "zero-survivor-tested-mechanisms")
    crosswalk.append({
        "external_id": match,
        "external_claim_or_paradigm": match,
        "project_route_or_node": rid,
        "exact_external_scope": "author-described framework; individual scopes vary",
        "exact_project_scope": name,
        "overlap_class": "partial-overlap" if match != "not directly comparable" else "not-comparable",
        "common_failure_mode": "no exact fixed-positive-integer bridge or no theorem advantage",
        "stronger_side": "not established",
        "theorem_advantage": "none sufficient for root promotion",
        "duplication_risk": "high" if rid in {"r13", "r14", "r16", "r20", "r24"} else "medium",
        "evidence_type": "frozen project research_product plus audited preprint taxonomy",
        "audit_status": status,
        "recommended_action": "retire as automatic sibling source; preserve scoped local results",
    })

for idx, name in enumerate(paradigms, 1):
    project = {
        1: "r20", 2: "AFI audit", 3: "r24", 5: "aperiodic carry/image cut", 7: "r13",
        8: "r14", 11: "Mersenne guardrail", 13: "distributional prior-art node", 15: "r16",
        20: "r18/r20", 22: "r24", 24: "r14", 27: "r19", 28: "r04", 29: "cycle discrete-log node",
    }.get(idx, "project guardrail or no direct route")
    crosswalk.append({
        "external_id": f"CHANG-PARADIGM-{idx:02d}",
        "external_claim_or_paradigm": name,
        "project_route_or_node": project,
        "exact_external_scope": "Theorem 13.1 author taxonomy; not a closed universe",
        "exact_project_scope": "route-specific frozen obligations only",
        "overlap_class": "meta-claim" if idx not in {1, 2, 11, 13, 22, 29} else "partial-overlap",
        "common_failure_mode": "distributional/finite/model statement lacks universal pointwise lift",
        "stronger_side": "not comparable without exact theorem statement",
        "theorem_advantage": "taxonomy supplies prior-art warning, not a new theorem",
        "duplication_risk": "high" if project.startswith("r") else "medium",
        "evidence_type": "preprint claim plus independent statement audit",
        "audit_status": "not-a-formal-claim for exhaustion; per-entry scope preserved",
        "recommended_action": "use as prior-art baseline; do not promote exhaustion",
    })

specials = [
    ("CHANG-WMH", "Weak Mixing Hypothesis", "distributional-to-pointwise bridge", "scope-conflict", "refuted as literally quantified"),
    ("CHANG-CIC", "Carry Independence Conjecture", "aperiodic positive-image/CIC bridge", "scope-conflict", "CIC-to-Collatz bridge refuted"),
    ("CHANG-FIBER57", "Fiber-57 invariant core", "finite/core anti-concentration", "partial-overlap", "absorption theorem refuted"),
    ("CHANG-CINFINITY", "Cantor tower and C_infinity intersect N", "Z_2-to-fixed-N bridge", "scope-conflict", "dichotomy incomplete"),
    ("CHANG-MERSENNE", "Mersenne bypass", "mandatory 2^N-1 falsifier", "independent-confirmation", "valid-local-result"),
    ("CHANG-SPECTRAL", "Cylinder-averaged spectral contraction", "r20 / distributional bridge", "partial-overlap", "lifting edge incomplete"),
    ("CHANG-DLOG", "Discrete-log cycle route", "periodic/cycle branch", "partial-overlap", "finite only; global Laurent bridge incomplete"),
    ("COLLATZ-LAB-LEAN", "Lean modular Lyapunov obstruction", "formal local no-go node", "external-stronger", "machine-checked stated theorem at narrow scope"),
    ("BARINA-2P71", "Finite verification below 2^71", "finite verification node", "independent-confirmation", "peer-reviewed finite result; full local replay unavailable"),
    ("CC-INDEX", "Collatz Challenge formalization workflow/index", "formalization/replay nodes", "not-comparable", "dated workflow status only"),
    ("DRAINED-APERIODIC-R01", "Drained aperiodic positive-image exclusion run", "OBL-N8-R01-APERIODIC-IMAGE", "partial-overlap", "zero survivors; open fixed-start image-rigidity cut"),
]
for sid, claim, project, overlap, status in specials:
    crosswalk.append({
        "external_id": sid, "external_claim_or_paradigm": claim, "project_route_or_node": project,
        "exact_external_scope": claim, "exact_project_scope": project,
        "overlap_class": overlap, "common_failure_mode": "domain/quantifier/lifting or bounded-evidence gap",
        "stronger_side": "external only at explicitly audited local scope",
        "theorem_advantage": "local guardrail or scoped evidence only; no root closure",
        "duplication_risk": "high" if overlap in {"partial-overlap", "independent-confirmation"} else "medium",
        "evidence_type": "pinned paper/repository/project run and independent audit",
        "audit_status": status, "recommended_action": "encode as DAG evidence with unchanged open root boundary",
    })

claims = [
    ("CL-001", "Chang paper proves Collatz", "refuted", "Paper explicitly says it does not prove Collatz."),
    ("CL-002", "Fixed finite valuation word has an exact dyadic cylinder/product law", "valid-local-result", "Finite-dimensional ensemble statement only."),
    ("CL-003", "Mersenne family defeats fixed-depth extinction", "valid-local-result", "2^N-1 realizes arbitrarily long v=1 growth prefixes."),
    ("CL-004", "Depth-D compatible words count is 2*3^(D-1)", "refuted", "D=2 claims six binary words; only four exist."),
    ("CL-005", "WMH holds for every odd start", "refuted", "n0=1 yields empirical delta at 1."),
    ("CL-006", "CIC implies full Collatz", "refuted", "Leaving {1,2} grammar is not convergence or first descent."),
    ("CL-007", "C_infinity natural point is trivial or tends to infinity", "incomplete", "Large cycle and unbounded-not-tending branches remain."),
    ("CL-008", "Fiber-57 universal absorption", "refuted", "Exact r=2,s=59,L=12 counterexample."),
    ("CL-009", "Cylinder spectral contraction implies pointwise/density-1 convergence", "incomplete", "Deterministic-orbit probability bridge fails."),
    ("CL-010", "Paradigm Exhaustion is a theorem", "not-a-formal-claim", "No closed universe or coverage proof."),
    ("CL-011", "D>2^F for all L via Laurent", "incomplete", "Definitions and specialization absent; finite exact test only."),
    ("CL-012", "Tuli Lean artifact proves universal Collatz", "refuted", "Narrow obstruction theorem only."),
    ("CL-013", "Barina verifies all positive integers", "refuted", "Published scope is finite n<2^71."),
    ("CL-014", "Tao/Terras almost-all results imply universal termination", "refuted", "Density does not imply empty exception set."),
]


def write_json(path: Path, value: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    text = "".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in rows)
    path.write_text(text, encoding="utf-8")


write_json(OUT / "intake/SOURCE_MANIFEST.json", {
    "schema_version": "collatz-literature-source-manifest/v1", "run_id": RUN.name,
    "retrieval_cutoff_utc": RETRIEVED, "source_count": len(sources), "sources": sources,
    "integrity_does_not_imply_mathematical_truth": True,
})
write_json(OUT / "intake/PUBLICATION_STATUS_LEDGER.json", {
    "schema_version": 1,
    "records": [{"source_id": s["source_id"], "source_type": s["source_type"],
                 "peer_review_status": s["peer_review_status"],
                 "formalization_status": s["formalization_status"],
                 "machine_checked_scope": s["machine_checked_scope"]} for s in sources],
})
write_json(OUT / "intake/REPRODUCIBILITY_LEDGER.json", {
    "schema_version": 1,
    "records": [{"source_id": s["source_id"], "version": s["commit_or_version"],
                 "sha256": s["sha256"], "status": s["reproducibility_status"],
                 "limitations": s["known_limitations"]} for s in sources],
})
write_jsonl(OUT / "intake/CLAIM_INVENTORY.jsonl", [
    {"claim_id": cid, "statement": statement, "verdict": verdict, "scope_note": note,
     "root_implication": "none", "audit_status": "independently audited"}
    for cid, statement, verdict, note in claims
])
write_json(OUT / "crosswalk/LITERATURE_PROJECT_CROSSWALK.json", {
    "schema_version": "collatz-literature-project-crosswalk/v1", "run_id": RUN.name,
    "row_count": len(crosswalk), "rows": crosswalk,
})
write_jsonl(OUT / "crosswalk/DUPLICATION_AND_NOVELTY_LEDGER.jsonl", [
    {"id": row["project_route_or_node"], "external_id": row["external_id"],
     "overlap_class": row["overlap_class"], "duplication_risk": row["duplication_risk"],
     "theorem_advantage": row["theorem_advantage"], "action": row["recommended_action"]}
    for row in crosswalk
])

audit_rows = [
    {"claim_id": cid, "statement": statement, "verdict": verdict,
     "strongest_surviving_result": note if verdict in {"valid-local-result", "incomplete"} else "none beyond narrower dependencies",
     "earliest_decisive_failure": note, "universal_collatz_implication": False}
    for cid, statement, verdict, note in claims
]
write_jsonl(OUT / "audits/PRIORITY_CLAIM_AUDIT_LEDGER.jsonl", audit_rows)
write_json(OUT / "audits/EXTERNAL_EVIDENCE_VERDICTS.json", {
    "schema_version": 1, "overall": "incomplete", "collatz_proved": False,
    "counts": {v: sum(1 for row in audit_rows if row["verdict"] == v) for v in sorted({r["verdict"] for r in audit_rows})},
    "decisive_failures": ["C.52 conclusion reversed under its own ergodicity premise",
                           "fixed-orbit theorem 9.143 uses ensemble probability without a bridge",
                           "CIC does not cover arbitrary nonconvergent orbits",
                           "WMH is false under its literal quantifiers",
                           "Fiber-57 absorption has an exact counterexample"],
    "strongest_survivors": ["finite dyadic cylinder law", "Mersenne bypass", "narrow Lean arithmetic obstruction", "published finite Barina scope"],
})

print(json.dumps({"sources": len(sources), "crosswalk_rows": len(crosswalk), "claims": len(claims)}, sort_keys=True))

