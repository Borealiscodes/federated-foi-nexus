---
title: "From Passive JSON Datasets to Federated MCP Aggregation: Structural Distinctions, Open-Data Case Studies, and Research Directions for Cross-Border FOI"
author: "Borealis Serenity Hedling (Borealiscodes)"
orcid: "0009-0004-7968-5707"
project: "federated-foi-nexus"
license: "CC-BY-4.0"
date: "2026-12-24"
status: "Working Preprint"
---

# From Passive JSON Datasets to Federated MCP Aggregation: Structural Distinctions, Open-Data Case Studies, and Research Directions for Cross-Border FOI

## Abstract

JavaScript Object Notation (JSON) has become the de facto lingua franca of modern civic infrastructure, spanning proactive open-data portals, reactive Freedom of Information (FOI) tracking layers, and emerging Model Context Protocol (MCP) tool servers. Yet treating all JSON-mediated civic systems as functionally interchangeable obscures a critical architectural divide. At rest, static JSON datasets and declarative Git manifests provide tamper-evident, offline-capable ground truth that can be audited on resource-constrained edge devices. In motion, MCP aggregation over JSON-RPC 2.0 operates as a stateful, bidirectional execution layer that federates live tool calls and heterogeneous endpoints for Large Language Models (LLMs). Using Connecticut’s Department of Consumer Protection (DCP) Socrata endpoints alongside the `federated-foi-nexus` architecture as empirical anchors, this preprint formalizes the distinction between **passive JSON data artifacts** and **active JSON-RPC execution protocols**. It concludes by outlining concrete research directions for bridging residency-gated FOI regimes, local SQLite FTS5 indexing, and federated agentic retrieval without sacrificing offline verifiability or edge hygiene.

---

## 1. The JSON Ubiquity Layer: Proactive Open Data and the CT DCP Case Study

Over the past decade, public-sector transparency initiatives have steadily shifted from releasing opaque, static document dumps (scanned PDFs and proprietary spreadsheets) toward exposing structured, machine-readable endpoints. Across federal, state, and supranational jurisdictions—including the U.S. Project Open Data (`data.json`), Socrata-powered municipal portals, and CKAN-backed European catalogs such as the Netherlands' `data.overheid.nl` and `data.europa.eu`—JSON has emerged as the primary serialization format for tabular records and catalog metadata.

Connecticut’s Department of Consumer Protection (DCP) provides a clear operational illustration of why JSON serialization fundamentally alters public-records utility. While clinical access to individual patient dispensation histories remains strictly regulated under the Connecticut Prescription Monitoring and Reporting System (CPMRS), the agency publishes aggregate monthly controlled-substance prescription counts by drug schedule via Connecticut’s Socrata open-data portal (`data.ct.gov`, dataset `6ynn-uiqx`). Exposing these records as a native JSON endpoint resolves three chronic bottlenecks in civic data auditing:

1. **Zero-Dependency Ingestion:** Every mainstream runtime—including Python's standard library (`json`, `urllib`) on constrained ARM64/Termux environments—parses JSON natively without requiring heavy third-party OCR pipelines or brittle PDF table extractors.
2. **Edge-Filtered Querying:** Rather than forcing researchers to download monolithic archive files, Socrata’s Open Data API (SODA) allows clients to append query parameters directly to the HTTP request (e.g., filtering by drug schedule or reporting month), minimizing bandwidth and local storage overhead.
3. **Deterministic Schema Validation:** Predictable key-value structures enable automated longitudinal pipelines to ingest, validate, and cross-reference public-health metrics across time without manual schema repair.

However, proactive open-data portals represent only half of the transparency landscape. They reflect what state agencies *choose* to publish in aggregated form. When researchers, journalists, or survivors of state action seek non-proactive records—such as detention logs, diplomatic cables, or algorithmic audit trails—they must rely on reactive Freedom of Information (FOI) and Subject Access Request (SAR) mechanisms, where JSON adoption remains uneven and structurally distinct.

---

## 2. Reactive FOI Metadata in JSON: Official APIs, Civic Middleware, and Declarative Git Manifests

Whereas proactive open-data portals serialize **the underlying records themselves** into JSON, reactive Freedom of Information ecosystems use JSON primarily to serialize **the procedural metadata surrounding a request**—who asked for what, which authority received it, statutory response deadlines, and disclosure status. Across jurisdictions, this reactive JSON layer is fragmented across three distinct tiers:

### 2.1 Official Government Request & Statistical APIs
Only a small fraction of public bodies expose live FOI intake or request tracking via JSON APIs:
* **Intake Interoperability (`FOIA.gov`):** The U.S. federal `FOIA.gov` Interoperability API exposes a RESTful JSON specification (`api.foia.gov/api`) enabling external tools to submit structured `POST` payloads—containing requester contact fields, agency component UUIDs, fee-waiver justifications, and Base64-encoded attachments—directly into participating federal agency case-management systems.
* **Aggregate Outcome Feeds (e.g., Ireland `data.gov.ie`):** Several national transparency portals publish periodic FOI statistical returns (request volumes, grant/refusal rates, and requester categories) in JSON alongside CSV and XML, enabling macro-level compliance auditing without exposing individual request threads.

### 2.2 Civic Middleware Platforms (`Alaveteli` and `MuckRock`)
Because most national and sub-national statutes—such as Canada’s *Access to Information Act* (ATIA) or New Zealand’s *Official Information Act 1982* (OIA)—rely on web forms, email intake, or bespoke portals without public APIs, civic-tech platforms act as a JSON translation layer:
* **Alaveteli Instances (`WhatDoTheyKnow`, `AskTheEU`, `FragDenStaat`):** Any request thread, public authority profile, or event feed on an Alaveteli deployment can be retrieved as structured JSON simply by appending `.json` to its URL (e.g., `/api/v2/request/<id>.json`), while an accompanying Write API allows public bodies to publish official FOI disclosure logs directly into the platform.
* **MuckRock (`https://muckrock.com`):** Exposes a comprehensive REST/JSON API that programmatically bridges automated request filing (`POST /requests/`) with status polling and document-level metadata across U.S. federal, state, and municipal agencies.

### 2.3 Declarative Cross-Border Manifests (`federated-foi-nexus`)
While civic middleware standardizes domestic or regional request tracking, it does not resolve **jurisdictional standing barriers**—where non-residents or non-citizens are legally barred from filing under one statute (e.g., Canada ATIA, India RTI, or U.S. Privacy Act § 552a) and must pair their inquiry with a mirror request in an open-standing jurisdiction (e.g., U.S. FOIA, UK FOIA, Sweden, or Estonia).

In the `federated-foi-nexus` architecture, lightweight plain-text `YAML/JSON` manifests (`manifests/requests/<iso>/<slug>.yaml`, kept strictly under 2 MB) bridge this gap by encoding cross-jurisdictional metadata as version-controlled state:
* **Standing & Bilateral Linking:** Each manifest explicitly declares standing constraints (`open_standing` vs. `domestic_partner_needed`) alongside cryptographic or URI links to mirror filings across borders.
* **Deterministic Local Compilation:** Rather than depending on a centralized cloud API that could become a single point of failure or surveillance target, `tools/build_index.py` parses these plain-text manifests using only Python’s standard library to compile an offline **SQLite FTS5** search database paired with `u64` ontological bitmasks.

Crucially, across all three tiers—government APIs, civic middleware, and Git manifests—**the actual responsive documents almost always arrive as unstructured PDF scans**. JSON governs the *envelope* and *index*, while the evidentiary payload remains locked in binary documents that must be quarantined (`corpus/pdfs/`) and extracted into verified plain-text transcripts (`transcripts/`).

---

## 3. Architectural Distinction: Passive JSON Datasets vs. Active MCP Aggregation over JSON-RPC 2.0

As AI-assisted research workflows mature, a common conceptual conflation arises between **exposing public records as JSON datasets** and **aggregating data sources via the Model Context Protocol (MCP)**. Although both rely on JavaScript Object Notation as their underlying wire syntax, they operate at entirely different layers of the computing stack and enforce opposite trade-offs regarding state, verifiability, and execution.

### 3.1 Static JSON Artifacts: Data at Rest
Proactive open-data feeds (such as CT DCP’s Socrata endpoint) and declarative Git manifests (`federated-foi-nexus`) represent **passive state**. A static JSON file or REST `GET` resource describes *what exists*: a monthly prescription count, an agency UUID, a statutory deadline, or a SHA-256 transcript checksum. 
* **Stateless & Cacheable:** Once retrieved or cloned via Git, a JSON document is self-contained, immutable under cryptographic commit hashing (`git commit -S`), and inspectable without an active network connection or orchestrating runtime.
* **Client-Driven ETL:** Merging multiple sources—such as correlating U.S. FOIA disclosures with CT DCP aggregate prescription trends—requires an explicit Extract-Transform-Load (ETL) step written by the researcher (e.g., compiling manifests into a local SQLite FTS5 database).

### 3.2 MCP Aggregation: Procedural Execution over JSON-RPC 2.0
By contrast, **Model Context Protocol (MCP)** uses **JSON-RPC 2.0** not as a storage format, but as a **stateful, bidirectional remote procedure call (RPC) transport** connecting an AI host application (client) to external capabilities (MCP servers). Instead of passively holding records, an MCP message encodes an *intent to execute* (`"method": "tools/call"`, `"resources/read"`, or `"prompts/get"`) over standard input/output (`stdio`) or HTTP with Server-Sent Events (SSE).
* **Dynamic Federated Routing:** An MCP host can connect simultaneously to multiple independent MCP servers—for instance, one server wrapping Connecticut’s Socrata API, a second wrapping the `FOIA.gov` or `MuckRock` API, and a third querying a local `federated-foi-nexus` SQLite FTS5 index—allowing an LLM to orchestrate cross-source queries dynamically within a single reasoning loop.
* **Runtime Schema Discovery:** Unlike a static JSON file whose structure must be known or parsed ahead of time, MCP servers expose self-describing capability manifests (`tools/list`) at runtime, letting an agent discover available filters, bitmask flags, or API parameters on the fly.

### 3.3 Comparative Matrix

| Architectural Dimension | Passive JSON Datasets (e.g., CT DCP / Git Manifests) | MCP Aggregation (JSON-RPC 2.0) |
| :--- | :--- | :--- |
| **Ontological Role** | **Data at Rest:** Serialized records, counts, or declarative request metadata. | **Execution in Motion:** Bidirectional RPC protocol invoking tools, queries, and resources. |
| **Communication Pattern** | **Unidirectional Pull:** Stateless HTTP `GET` or local filesystem read. | **Stateful Session:** Lifecycle-managed handshake (`initialize`) over `stdio` or HTTP/SSE. |
| **Aggregation Mechanism** | **Ahead-of-Time ETL:** Manual or scripted merging into local databases (e.g., SQLite FTS5). | **Just-in-Time Federation:** Host routes LLM tool calls across multiple live servers concurrently. |
| **Offline & Edge Viability** | **High:** Zero-dependency clones (`< 5 MB`) operate fully offline on ARM64/Termux devices. | **Low-to-Medium:** Requires an active host-server process loop and live network access for remote APIs. |
| **Auditability & Provenance** | **Deterministic:** Directly hashable (`SHA-256`) and signable via Git commits (`Ed25519`). | **Procedural / Ephemeral:** Requires explicit logging of RPC request/response traces to audit outputs. |

### 3.4 Architectural Synthesis: Ground Truth vs. Orchestration
Recognizing this distinction prevents a dangerous failure mode in civic tech: replacing durable, verifiable records with ephemeral API wrappers. If a grassroots FOI archive relies solely on live MCP servers querying remote government APIs, any silent endpoint deprecation, rate limit, or political takedown erases the researcher's evidentiary base. Conversely, when **passive JSON/YAML manifests and compiled SQLite FTS5 indexes serve as the canonical local layer**, an MCP server can safely sit *on top* of that local database as a read-only query adapter—giving AI agents structured access without surrendering offline resilience or cryptographic provenance.


---

## 4. Residency Gates, Edge Hygiene, and Local Compilation Architecture

Technical interoperability alone does not guarantee access to public records. Across many jurisdictions, statutory standing rules fragment cross-border inquiries before a single API call or filing can succeed, while heavy binary disclosures threaten the usability of grassroots archives on constrained hardware.

### 4.1 Statutory Standing Barriers and Cross-Border Mirroring
While proactive portals like Connecticut's open-data catalog expose aggregate statistics globally, reactive disclosure laws remain sharply divided by nationality and residency:
* **Open-Standing Jurisdictions:** Statutes such as the U.S. FOIA, the UK FOIA, and Nordic access regimes generally allow any natural person—regardless of citizenship or residence—to request public records.
* **Residency-Gated Jurisdictions:** Laws including Canada's *Access to Information Act* (ATIA), New Zealand's *Official Information Act* (OIA), India's *Right to Information Act* (RTI), and the U.S. *Privacy Act* restrict direct filing rights to citizens, permanent residents, or domestic entities. Similarly, non-EU public bodies frequently invoke sovereign immunity or national-security exemptions to dismiss cross-border GDPR Article 15 Subject Access Requests, even when human-rights obligations under UNCAT or UN Resolution 9/11 are implicated.

To navigate this asymmetry without centralizing sensitive requester data on vulnerable cloud servers, `federated-foi-nexus` models cross-border inquiries as **paired bilateral records**. Declarative manifests link a blocked domestic request with an open-standing mirror filing—for example, requesting diplomatic correspondence or shared intelligence records from an agency in an open-standing state—while preserving tamper-evident cryptographic commit history.

### 4.2 Binary Quarantine and Edge-Safe Storage Hygiene
A core failure mode of Git-backed transparency projects is repository bloat caused by committing multi-megabyte scanned PDFs directly into version control history. Once large binaries enter a standard Git tree, cloning becomes prohibitive on mobile networks or low-storage ARM64 devices.

To preserve edge accessibility, the architecture enforces strict separation between **metadata/text** and **raw binaries**:
* **Lightweight Core Layers:** Structured YAML/JSON request manifests and extracted plain-text disclosures remain compact (typically just a few megabytes in total), allowing auditors on mobile terminals to perform shallow, blobless sparse checkouts (`--filter=blob:none --sparse`) in seconds.
* **On-Demand Binary Quarantine:** Raw PDF scans are isolated into a dedicated directory marked as binary in Git attributes and excluded from default sparse checkouts. Individual files are fetched only when a researcher needs to verify an original page image, while oversized multi-volume collections are offloaded to persistent external archives (such as Zenodo DOI deposits or release artifacts).

### 4.3 Local Compilation: SQLite FTS5 and `u64` Bitmask Indexing
Rather than relying on remote search clusters or external vector databases that require heavy dependencies and continuous connectivity, a zero-dependency Python standard-library script compiles the repository's plain-text manifests and transcripts into a single local **SQLite FTS5** database.

Pairing full-text search with **64-bit unsigned integer (`u64`) ontological bitmasks** provides rapid, deterministic filtering on low-power hardware:
* **Single-Instruction Set Filtering:** Jurisdictional traits, standing requirements, treaty cross-walks, and thematic boundaries map onto individual bit positions inside a 64-bit integer column, allowing SQLite to evaluate complex multi-constraint filters via fast bitwise `AND` operations (`(flags & mask) = mask`) before ranking full-text matches.
* **Safe Bridge to Local MCP Servers:** Because the compiled SQLite file is deterministic, self-contained, and completely offline, an optional local MCP server can wrap it over `stdio` as a read-only tool—letting an AI assistant execute complex bitmask-filtered queries across cross-border disclosures without exposing the archive to third-party cloud indexing.

---

## 5. Concrete Research Directions and Future Work

Bridging passive open-data feeds, declarative FOI manifests, and active JSON-RPC agent protocols opens several concrete engineering and legal-informatics research avenues:

### 5.1 Standardized Cross-Border FOI Manifest Schemas (JSON Schema / DCAT Alignment)
* **Problem:** While proactive open-data catalogs align around W3C DCAT and Project Open Data (`data.json`), reactive FOI tracking platforms (`FOIA.gov`, `Alaveteli`, `MuckRock`) use incompatible field names for agency identifiers, statutory deadlines, exemption codes, and standing rules.
* **Research Direction:** Develop a lightweight, interoperable JSON Schema extension (`foi-manifest-v1`) that maps domestic exemption statutes and standing classifications (`open_standing`, `residency_gated`, `sar_only`) onto standardized metadata fields, enabling automated bilateral mirror matching across Git forks and civic APIs.

### 5.2 Offline-First MCP Adapters for Verifiable Local Archives
* **Problem:** Most contemporary MCP servers assume continuous cloud connectivity and wrap mutable third-party REST APIs, exposing civic researchers to silent upstream edits, rate limits, and metadata leakage.
* **Research Direction:** Formalize reference patterns for **local-first, read-only MCP servers** (`stdio` transport) operating strictly over cryptographically verified local artifacts—specifically compiled SQLite FTS5 + `u64` bitmask databases built from signed Git commits (`Ed25519`).

### 5.3 Bitmask Ontology Compression for Comparative Human-Rights Law
* **Problem:** Cross-referencing domestic administrative appeals with international instruments (such as UN HRC Resolution 9/11, UNCAT Articles 12–14, and GDPR Articles 3, 15, and 23) requires multi-dimensional filtering that scales poorly on low-memory mobile devices when implemented via heavy relational joins or dense vector embeddings.
* **Research Direction:** Benchmark `u64` and `u128` ontological bitmask encodings against traditional relational schemas and quantized embeddings on ARM64 hardware, measuring query latency, memory footprint, and recall precision across multi-jurisdictional legal corpora.

### 5.4 Cryptographic Provenance Pipelines for Responsive PDFs
* **Problem:** Even when request metadata is standardized in JSON, responsive agency disclosures arrive predominantly as rasterized or unverified PDFs, creating a trust gap between raw binaries and extracted plain-text transcripts.
* **Research Direction:** Design reproducible, deterministic OCR and text-extraction pipelines that embed per-page SHA-256 hashes and signing receipts directly into manifest sidecars, allowing edge auditors to verify transcript integrity without downloading multi-hundred-megabyte source scans.

### 5.5 Automated Longitudinal Diffing of Proactive vs. Reactive Transparency
* **Problem:** Agencies occasionally quietly alter, deprecate, or omit fields in proactive open-data JSON feeds (such as public-health or enforcement datasets) without formal notice.
* **Research Direction:** Build lightweight, Git-scheduled diffing monitors that snapshot public Socrata/CKAN JSON endpoints over time, automatically generating draft FOI manifest templates whenever schema fields or reporting cohorts disappear from proactive feeds.

---

## Conclusion

JSON’s ubiquity across modern civic infrastructure masks an essential architectural boundary between **data at rest** and **execution in motion**. Proactive open-data endpoints—exemplified by Connecticut DCP’s Socrata controlled-substance feeds—and declarative Git manifests (`federated-foi-nexus`) derive their civic value from immutability, low-dependency parsing, and offline verifiability. Conversely, MCP aggregation over JSON-RPC 2.0 excels at dynamic, multi-source orchestration during active investigation. By keeping passive JSON/YAML manifests and locally compiled SQLite FTS5 indexes as the canonical, cryptographically signed foundation—and treating JSON-RPC tool servers strictly as optional, read-only query adapters—researchers and survivors can harness modern agentic retrieval without surrendering edge accessibility or evidentiary resilience.

---

## References

* Access to Information Act, R.S.C. 1985, c. A-1 (Can.). https://justice.gc.ca
* Anthropic. (2024). *Model Context Protocol specification* [Computer software documentation]. https://modelcontextprotocol.io
* Connecticut Department of Consumer Protection. (2026). *Prescription Monitoring Program: Controlled substance prescriptions by drug schedule* [Data set]. Connecticut Open Data Portal. https://ct.gov
* European Parliament & Council of the European Union. (2016). Regulation (EU) 2016/679 (General Data Protection Regulation). *Official Journal of the European Union*, *L 119*, 1–88. https://europa.eu
* Hedling, B. S. (2026). *federated-foi-nexus* [Computer software]. GitHub. https://github.com
* JSON-RPC Working Group. (2013). *JSON-RPC 2.0 specification*. https://jsonrpc.org
* Ministerie van Binnenlandse Zaken en Koninkrijksrelaties. (2026). *Overheid.nl open data portal (CKAN API v3)* [Data set]. https://overheid.nl
* MuckRock Foundation. (2026). *MuckRock API v2 documentation*. https://muckrock.com
* mySociety. (2026). *Alaveteli JSON and Write API documentation*. https://alaveteli.org
* Official Information Act 1982 (N.Z.). https://legislation.govt.nz
* Privacy Act of 1974, 5 U.S.C. § 552a (1974). https://justice.gov
* Right to Information Act, No. 22 of 2005 (India). https://rti.gov.in
* United Nations General Assembly. (1984). *Convention against Torture and Other Cruel, Inhuman or Degrading Treatment or Punishment* (Resolution 39/46). https://ohchr.org
* United Nations Human Rights Council. (2008). *Right to the truth* (Resolution 9/11, UN Doc. A/HRC/RES/9/11). https://ohchr.org
* U.S. Department of Justice, Office of Information Policy. (2026). *FOIA.gov Interoperability API specification*. https://foia.gov
* U.S. General Services Administration. (2026). *Project Open Data: data.json schema*. https://data.gov
* World Wide Web Consortium. (2024). *Data Catalog Vocabulary (DCAT) – Version 3* (W3C Recommendation). https://w3.org
