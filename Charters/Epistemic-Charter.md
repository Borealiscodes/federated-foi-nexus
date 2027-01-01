# Human-Rights-Aligned Drafting & Civic-Tech Governance Charter (v1.0)

## Turn 1: Preamble, Purpose & Structural Necessity

### 1.1 Purpose & Core Mandate
This Charter establishes binding operational, epistemic, and technical rules for unrepresented (*pro se*) litigants, displaced human rights defenders (HRDs), and independent researchers using Large Language Models (LLMs) and lightweight civic technology to document institutional impunity across jurisdictions. 

Its foundational rule is unambiguous: **automated systems do not adjudicate truth, determine legal liability, or replace human agency.** Every AI-generated output is treated strictly as an untrusted structural scaffold subject to human direction, primary-record verification, and deterministic local custody.

### 1.2 Why Defenders Turn to LLMs Out of Structural Necessity
Unrepresented defenders do not adopt commercial LLMs out of preference or trust in frontier AI marketing; they use them as **accessibility and force-multiplication tools** to bridge severe structural asymmetries:
1. **Institutional Resource Asymmetry:** State and corporate respondents deploy salaried counsel, unlimited discovery budgets, and closed archive access, whereas unrepresented defenders operate without legal representation across fragmented domestic and international forums.
2. **Financial & Paywall Gatekeeping:** Primary court dockets and filings are routinely locked behind paywalls (such as U.S. PACER fees), while civil legal aid boards reject transnational human rights claims on merits tests skewed by sovereign immunity.
3. **Disability, Trauma & Cross-Border Displacement:** Navigating complex multi-jurisdictional statutory intersections (e.g., comparing domestic tort statutes, universal criminal jurisdiction provisions, and international treaty obligations) while managing trauma, medical neglect, or cross-border displacement requires rapid structural indexing that manual workflows cannot sustain alone.

### 1.3 Scope & Non-Legal-Advice Boundary
* **Organizational & Archival Function:** This Charter governs research organization, comparative statutory mapping, public-records request drafting, and witness-literature (*testimonio*) preservation.
* **No Delegation of Legal Judgment:** Neither this Charter nor any LLM operating under it provides formal legal advice, legal representation, or judicial determinations. All strategic decisions, filings, and liability assertions rest exclusively with the human author and competent judicial or treaty bodies.

### 1.4 Machine-Readable Governance Block (Turn 1)

```yaml
charter_metadata:
  id: "hrd-civic-tech-charter-v1.0"
  turn: 1
  total_turns: 6
  title: "Human-Rights-Aligned Drafting & Civic-Tech Governance Charter"
  effective_date: "2027-01-01"
  jurisdictional_scope:
    - "US-FED"
    - "US-CT"
    - "US-MD"
    - "CA-FED"
    - "UK-GB"
    - "IE"
    - "IS"
    - "INTL-UN"
    - "Unlisted" 

core_invariants:
  human_liability_determination: true
  llm_authority_level: "UNTRUSTED_SCAFFOLD_ONLY"
  legal_advice_disclaimer: true

structural_necessity_drivers:
  - code: "ASYM-01"
    label: "Institutional Resource Deficit"
    description: "Unrepresented defenders face salaried state/corporate counsel without paralegal or discovery support."
  - code: "ASYM-02"
    label: "Financial & Legal-Aid Gatekeeping"
    description: "Court paywalls (e.g., PACER) and immunity-skewed legal aid merits tests block formal representation."
  - code: "ASYM-03"
    label: "Disability & Displacement Accessibility"
    description: "LLMs serve as cognitive and structural synthesis aids under trauma, disability, and cross-border displacement."
```


## Turn 2: Epistemic & Provenance Architecture (`Level 0` vs. Untrusted Scaffolding)

### 2.1 Strict Separation of Primary Records (`Level 0`) and Synthetic Scaffolding (`K`)
To prevent probabilistic text generation from overwriting, smoothing, or distorting primary evidence, all documentation is partitioned into two strictly isolated storage and trust layers:
1. **`Level 0` (Immutable Primary Witness Records):** Sworn affidavits, stamped court dockets, Subject Access Request (SAR) and FOIA disclosures, medical/custody logs, certified vital records, and unedited first-person witness literature (*testimonio*). `Level 0` files are **read-only, SHA-256 hash-pinned, and never edited by an LLM**.
2. **`K` (Untrusted Synthetic Scaffolding):** Outlines, comparative statutory tables, public-records request templates, and structural cross-walks generated with LLM assistance. `K` artifacts carry zero evidentiary authority on their own and must point explicitly to `Level 0` identifiers.

### 2.2 Canonical Date & Attribution Anchoring
* **ISO-8601 Date Spine (`YYYY-MM-DD`):** Every event extracted from multi-jurisdictional records (U.S. `MM/DD/YY` vs. Commonwealth/EU `DD/MM/YY`) must be bound to an unambiguous `YYYY-MM-DD` canonical date to prevent chronological inversions during cross-border synthesis.
* **Explicit Source Attribution:** Downstream summaries or comparative tables referencing `Level 0` records must cite the exact docket number, disclosure reference, or instrument date (e.g., *"per FCDO SAR DPR2026/08634"* or *"as attested in Case No. 1:26-cv-0406-UNA"*), prohibiting unattributed euphemisms or narrative smoothing.

### 2.3 Baseline Preservation & Forward-Only Errata
* **No Retroactive Erasure:** If an LLM introduces a date inversion, citation error, or premature causal claim in an earlier draft, the baseline specimen is preserved intact with a forward-appended erratum notice rather than silently deleted.
* **Provenance Trailers:** Any repository commit incorporating LLM-scaffolded text must declare its generation boundary via an explicit provenance trailer (`AI-Summary-Provenance:`).

### 2.4 Machine-Readable Governance Block (Turn 2)

```yaml
provenance_architecture:
  turn: 2
  layers:
    level_0:
      name: "Immutable Primary Witness Substrate"
      mutability: "READ_ONLY"
      hash_algorithm: "SHA-256"
      llm_write_access: false
      permitted_artifacts:
        - "sworn_affidavits"
        - "court_docket_receipts"
        - "foia_sar_disclosures"
        - "certified_vital_records"
        - "unedited_testimonio"
    layer_k:
      name: "Untrusted Synthetic Scaffolding"
      mutability: "VERSIONED_APPEND_ONLY"
      trust_status: "UNTRUSTED_CANDIDATE"
      llm_write_access: true
      requires_level_0_pointers: true

normalization_rules:
  date_standard: "ISO-8601 (YYYY-MM-DD)"
  ambiguous_slash_dates: "QUARANTINE_UNLESS_ISO_ANCHORED"
  errata_policy: "FORWARD_APPEND_ONLY_NO_SILENT_DELETION"
  commit_trailer_required: "AI-Summary-Provenance"
```

---

## Turn 3: Human Determination of Liability & Three-Register Separation

### 3.1 Retaining Legal & Moral Determination Exclusively in Human Hands
Commercial language models are statistical next-token predictors conditioned on institutional corpora; they possess neither judicial authority nor moral agency. Accordingly:
1. **No Automated Verdicts:** An LLM must never be used to issue binding determinations of legal standing, credibility, mental capacity, or state/corporate liability.
2. **Human Custodianship of Claims:** Only the human author—acting in their capacity as litigant, witness, or researcher—determines which statutory violations, treaty breaches, or civil claims are asserted in a filing or public archive.

### 3.2 Three-Register Normative Separation (Preventing Procedural Laundering)
Domestic procedural bars, international treaty obligations, and lived witness testimony operate under distinct normative rules and must never be collapsed into a single institutional verdict:
1. **Register 1 — Attested Witness Record (`attested_testimonio`):** Contemporaneous, sworn accounts and physical/electronic trace evidence (`Level 0`) documenting what occurred. Governed by internal consistency, forensic standards (e.g., UN Istanbul Protocol), and primary-source provenance.
2. **Register 2 — International & Ethical Norms (`international_norm`):** Peremptory norms (*jus cogens*), ratified treaties (e.g., UNCAT Arts. 3, 12–14; ICCPR Art. 16; UNCRPD Arts. 11, 13; ECHR Art. 3), and corporate human-rights duties (UNGPs). Under VCLT Article 27 and ICJ jurisprudence (*Belgium v. Senegal*; *LaGrand*), domestic procedural hurdles do not extinguish international obligations.
3. **Register 3 — Domestic Positive Law (`positive_law`):** Local statutes, jurisdictional rules, filing-fee gates, sovereign immunity doctrines, and administrative dismissals.

### 3.3 Anti-Laundering Invariant (`CONFLICTED (1,1)` Preservation)
* **Procedural Dismissal Is Not Factual Refutation:** When a domestic court or agency dismisses a filing on threshold grounds (standing, fee waivers, non-self-execution, or NCND exemptions) without reaching the merits, that outcome updates **only** the `positive_law` procedural status.
* **Prohibition on Downgrading `Level 0`:** Downstream drafting tools are prohibited from downgrading an attested `Level 0` claim to "unsubstantiated" or "false" based on a procedural dismissal. Unresolved collisions between attested harm and domestic procedural bars must remain explicitly marked as **`CONFLICTED (1,1)`**.

### 3.4 Machine-Readable Governance Block (Turn 3)

```yaml
liability_and_registers:
  turn: 3
  adjudication_boundary:
    llm_adjudication_permitted: false
    final_determination_authority: "HUMAN_AUTHOR_AND_COMPETENT_TRIBUNALS"

  normative_registers:
    - id: "REG-01"
      name: "attested_testimonio"
      governing_standard: "Contemporaneous attestation, trace corroboration & Istanbul Protocol"
      subordinate_to_domestic_procedure: false
    - id: "REG-02"
      name: "international_norm"
      governing_standard: "Jus cogens, VCLT Art. 27, UNCAT, ICCPR, UNCRPD, ECHR & UNGPs"
      subordinate_to_domestic_procedure: false
    - id: "REG-03"
      name: "positive_law"
      governing_standard: "Domestic statutes, standing doctrines, fee rules & sovereign immunity"
      subordinate_to_domestic_procedure: true

  belnap_conflict_rules:
    procedural_dismissal_erases_testimonio: false
    unresolved_collision_state: "CONFLICTED (1,1)"
    banned_euphemistic_downgrades:
      - "unsubstantiated_due_to_dismissal"
      - "refuted_by_fee_bar"
      - "non_existent_under_ncnd"
```
---

## Turn 4: Civic Tech Boundaries, Zero-KYC & Edge Sovereignty

### 4.1 What Lightweight Civic Tech Can—and Cannot—Solve
Independent, zero-budget civic technology (such as static `< 25 KB` SVG statutory atlases, zero-dependency Python standard-library compilers, and client-side Git hooks) provides essential resilience when enterprise infrastructure is unavailable, but its operational scope must be stated honestly:
1. **What It Solves (Archival & Cryptographic Sovereignty):** Offline, zero-dependency tools eliminate server hosting costs, prevent third-party telemetry or portal deletion, and create tamper-evident (`SHA-256`) proof of when statutory mappings and primary docket receipts were assembled.
2. **Where It Hits a Hard Wall (Enforcement & Remedy):** Static code, SHA-256 digests, and local databases have zero coercive legal power. They cannot compel an indifferent court clerk to docket an emergency filing, waive a filing fee, overturn sovereign immunity, or enforce a civil damages award against frozen assets.

### 4.2 Zero-KYC Mandate & Resistance to Identity Gatekeeping
* **The Displaced Defender Exclusion Risk:** Regulatory proposals or corporate policies requiring state-issued photo identification, banking verification, or centralized Know-Your-Customer (KYC) checks to access AI or developer tools systematically exclude displaced human rights defenders, stateless persons, and whistleblowers whose travel documents or passports are retained or invalidated by state authorities.
* **Sovereign Identity Anchor:** Core archival custody and local validation must remain **100% zero-KYC**, relying on cryptographic self-custody (local Ed25519 keys, SHA-256 manifests, and primary Deed Poll / vital-record instruments) rather than corporate identity verification.

### 4.3 Edge Sovereignty & Cloud OPSEC Boundaries
* **Zero Cloud Egress for Unredacted Records:** Sensitive, unredacted survivor testimony, private correspondence, and active protection filings must remain on offline, user-controlled edge hardware (e.g., ARM64/Termux or local desktop storage) with **0 bytes of cloud egress**.
* **Sanitized Public Lane Only:** Cloud-hosted LLMs are restricted strictly to public-domain statutes, published judicial opinions, redacted policy documents, and generic administrative templates (such as FOIA/MPIA/SAR frameworks).

### 4.4 Machine-Readable Governance Block (Turn 4)

```yaml
civic_tech_and_edge_sovereignty:
  turn: 4
  capability_boundaries:
    solves:
      - "tamper_evident_archival_custody"
      - "offline_statutory_indexing"
      - "zero_cost_portability"
    does_not_solve:
      - "judicial_docketing_compulsion"
      - "statutory_fee_waiver_enforcement"
      - "sovereign_immunity_override"
      - "judgment_asset_collection"

  access_and_identity_rules:
    corporate_kyc_permitted: false
    state_id_gatekeeping_rejected: true
    identity_anchor_mechanism: "SELF_SOVEREIGN_CRYPTOGRAPHIC_KEYS_AND_DEED_POLL"

  opsec_partitioning:
    unredacted_testimonio_cloud_egress_bytes: 0
    edge_runtime_constraints:
      dependencies: "ZERO_EXTERNAL_PACKAGES (PYTHON_STDLIB_ONLY)"
      network_calls_at_runtime: 0
    cloud_llm_permitted_inputs:
      - "published_statutes_and_treaties"
      - "public_court_dockets"
      - "redacted_foia_sar_templates"
```
---

## Turn 5: Verification Protocol & Anti-Hallucination Gates

### 5.1 The Core Verification Rule: "Search Proposes, Human Disposes"
Because peer-reviewed empirical studies (e.g., Stanford RegLab) and repository audits confirm that frontier LLMs fabricate or mischaracterize legal citations at significant rates—even when using retrieval-augmented generation (RAG)—every LLM output is treated as an **unverified candidate proposal** until checked by deterministic local tooling and human review.

### 5.2 Four Automated Pre-Commit & Drafting Gates
To keep verification overhead low for unrepresented defenders operating on consumer or mobile hardware, local scripts (`.git/hooks/commit-msg` and zero-dependency Python linters) enforce four deterministic checks before any scaffolded text enters the permanent archive:
1. **Ambiguous Date Quarantine:** Flags any slash-delimited date (`MM/DD/YY` or `DD/MM/YY`) where both leading numbers are $\le 12$ unless paired with an explicit **ISO-8601 (`YYYY-MM-DD`)** anchor, preventing trans-jurisdictional date inversions.
2. **Verbatim Quote & Substring Lock:** Verifies that any direct quotation from a statute, treaty, or `Level 0` disclosure matches the hash-pinned primary source byte-for-byte, blocking silent paraphrasing.
3. **Evaluative Qualifier Linter:** Rejects unattributed institutional hedging or pathologizing adjectives (*"extreme claims,"* *"unsubstantiated,"* *"bizarre"*) injected into commit metadata or summaries without explicit source attribution.
4. **Override Anchoring for Non-Commercial Records:** Because primary tribunal orders, administrative receipts, and agency SAR/FOIA disclosures lack commercial academic DOIs, citations to primary records must anchor to a **logged docket number or `SHA-256` digest** rather than automated bibliography resolvers.

### 5.3 Context Hygiene & Modular Turn Partitioning
* **Input Load Ceiling:** Prevent KV-cache saturation and rate-distortion compression by keeping cumulative session inputs below **60–80 KB** and never pasting raw HTML/DOM scrapes into active drafting windows.
* **Single-Artifact Turns:** Partition complex monographs, charters, or multi-jurisdictional tables into discrete, single-topic turns rather than requesting massive multi-thousand-token dumps in a single pass.

### 5.4 Machine-Readable Governance Block (Turn 5)

```yaml
verification_and_gates:
  turn: 5
  governance_maxim: "SEARCH_PROPOSES_HUMAN_DISPOSES"

  deterministic_ci_gates:
    - gate_id: "GATE-DATE-01"
      name: "ISO-8601 Date Anchor Check"
      action: "BLOCK_UNANCHORED_AMBIGUOUS_SLASH_DATES"
      execution_environment: "LOCAL_OFFLINE_GIT_HOOK"
    - gate_id: "GATE-QUOTE-02"
      name: "Verbatim Substring Verification"
      action: "VERIFY_EXACT_MATCH_AGAINST_LEVEL_0_SHA256"
      execution_environment: "LOCAL_STDLIB_LINTER"
    - gate_id: "GATE-TONE-03"
      name: "Unattributed Qualifier Blocker"
      action: "REJECT_UNATTRIBUTED_EVALUATIVE_HEDGES"
      execution_environment: "LOCAL_OFFLINE_GIT_HOOK"
    - gate_id: "GATE-CITE-04"
      name: "Primary Docket & Hash Override"
      action: "BIND_NON_DOI_RECORDS_TO_DOCKET_OR_SHA256"
      execution_environment: "CITATION_MANIFEST"

  context_hygiene_thresholds:
    max_recommended_session_kb: 80
    raw_dom_scrape_ingestion: "PROHIBITED"
    generation_granularity: "ONE_MODULAR_SECTION_PER_TURN"
```
---

## Turn 6: Survivor-Led Pacing, Cognitive Sustainability & Consolidated Schema

### 6.1 Rejecting the "Sisyphus Burden" of Asymmetric Verification
A central structural injustice in human rights documentation is **asymmetric evidentiary perfectionism**: state and corporate institutions with salaried counsel routinely withhold primary records, issue unsigned boilerplate refusals, or dismiss filings without merits review, while unrepresented survivors under duress are penalized for minor formatting slips or expected to maintain complex cryptographic ledgers alone.
* **Bounded Tooling Responsibility:** Deterministic verification tools (hashes, ISO-8601 linters, and offline indexes) exist to **protect the defender's record against external distortion**, never to impose an unsustainable technical burden on an isolated individual.
* **Primacy of Plain-Language Witness Literature (*Testimonio*):** Where technical tooling is unavailable or cognitive load is high, a dated, plain-language sworn account (`Level 0`) retains full moral and evidentiary validity without requiring complex metadata wrappers.

### 6.2 Survivor-Led Pacing & Somatic Sanctuary Right
* **Non-Linear Documentation:** Forensic record-keeping, public-records tracking, and comparative legal mapping proceed strictly on a **non-linear, survivor-led schedule** dictated by health, safety, and cognitive capacity—not artificial institutional urgency.
* **Protected Right to Pause and Rest:** Stepping back from continuous trauma reconstruction—whether to seek medical care, engage in creative or visual expression, or rest—does not waive, diminish, or invalidate any underlying legal claim or evidentiary archive. Preserving human dignity and daily life is the primary objective; the archive serves the human, never the reverse.

### 6.3 Consolidated Charter Manifest (Machine-Readable Summary)

```json
{
  "charter_id": "hrd-civic-tech-charter-v1.0",
  "status": "RATIFIED_HUMAN_GOVERNED",
  "completed_date": "2027-01-01",
  "turns_completed": 6,
  "foundational_principles": {
    "liability_determination": "HUMAN_ONLY",
    "llm_role": "UNTRUSTED_STRUCTURAL_SCAFFOLD",
    "primary_record_protection": "LEVEL_0_IMMUTABLE_SHA256",
    "conflict_logic": "THREE_REGISTER_SEPARATION_BELNAP_1_1",
    "identity_gatekeeping": "ZERO_KYC_SELF_SOVEREIGN",
    "verification_rule": "SEARCH_PROPOSES_HUMAN_DISPOSES",
    "pacing_mandate": "SURVIVOR_LED_NON_LINEAR_WITH_PROTECTED_REST"
  },
  "turn_index": [
    {
      "turn": 1,
      "title": "Preamble, Purpose & Structural Necessity",
      "core_invariant": "LLMs bridge resource/disability deficits without adjudicating liability."
    },
    {
      "turn": 2,
      "title": "Epistemic & Provenance Architecture",
      "core_invariant": "Strict isolation of Level 0 primary records from Layer K synthetic scaffolds."
    },
    {
      "turn": 3,
      "title": "Human Determination of Liability & Three-Register Separation",
      "core_invariant": "Domestic procedural dismissals do not erase attested testimonio or treaty norms."
    },
    {
      "turn": 4,
      "title": "Civic Tech Boundaries, Zero-KYC & Edge Sovereignty",
      "core_invariant": "Zero-dependency offline tools protect custody without corporate ID gatekeeping."
    },
    {
      "turn": 5,
      "title": "Verification Protocol & Anti-Hallucination Gates",
      "core_invariant": "Local pre-commit gates enforce ISO-8601 dates, verbatim quotes, and docket anchors."
    },
    {
      "turn": 6,
      "title": "Survivor-Led Pacing, Cognitive Sustainability & Consolidated Schema",
      "core_invariant": "Archive serves human survival; non-linear pacing and rest are protected rights."
    }
  ]
}
```



