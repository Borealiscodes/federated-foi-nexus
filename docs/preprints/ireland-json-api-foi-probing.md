---
title: "API Ambition vs. Disclosure Silos: Auditing JSON Interoperability, Public Service Data Strategy 2030, and Internal Epistemic Readiness Across the Government of Ireland"
author: "Borealis Serenity Hedling (Borealiscodes)"
orcid: "0009-0004-7968-5707"
project: "federated-foi-nexus"
license: "CC-BY-4.0"
date: "2026-12-24"
status: "Working Preprint"
---

# API Ambition vs. Disclosure Silos: Auditing JSON Interoperability, Public Service Data Strategy 2030, and Internal Epistemic Readiness Across the Government of Ireland

## Abstract

The Government of Ireland has articulated an ambitious architectural vision for public-sector data interoperability, anchored by the Office of the Government Chief Information Officer (OGCIO) API Catalogue, the CKAN-backed `data.gov.ie` portal, and the *Public Service Data Strategy 2030*. Yet a stark structural divide persists between Ireland’s proactive service-delivery APIs and its reactive Freedom of Information (FOI) ecosystem under the *Freedom of Information Act 2014*. While central strategy documents champion machine-readable JSON interfaces, shared reference identifiers, and AI-ready data foundations, Section 8 FOI disclosure logs remain fragmented across departmental silos—published predominantly as static PDFs or spreadsheets, with only isolated pockets of native JSON adoption. This preprint examines the architectural gap between Ireland’s top-down API governance and its decentralized FOI operations. Furthermore, because Ireland’s FOI regime grants universal requester standing with zero initial filing fees, this paper develops a multi-tiered empirical FOI probing strategy designed to test how central authorities and line departments internally conceptualize JSON schemas, API interoperability, and emerging agentic interfaces such as Model Context Protocol (MCP) servers over JSON-RPC 2.0.

---

## 1. Ireland’s Dual-Track Data Architecture: OGCIO Standards, `data.gov.ie`, and Strategy 2030

Over the past decade, the Government of Ireland has steadily formalized machine-readable data exchange as a core pillar of public-service reform. Led by the Department of Public Expenditure, Infrastructure, Public Service Reform and Digitalisation (DPER) and the Office of the Government Chief Information Officer (OGCIO), this architecture rests on three interlocking components:

1. **National Open Data Portal (`data.gov.ie`) and CKAN Action API v3:** Governed by Ireland’s *National Open Data Strategy 2023–2027* and aligned with the European Union’s Open Data Directive (Directive (EU) 2019/1024) on High-Value Datasets (HVDs), `data.gov.ie` aggregates over 23,000 datasets across public bodies. By exposing a standard CKAN Action API (`data.gov.ie/api/3/action/`), the portal allows external researchers to query package metadata, resource URIs, and datastore tables programmatically in JSON.
2. **Public Service Data Catalogue & PSB API Catalogue (`datacatalogue.gov.ie`):** To eliminate point-to-point integration friction and implement the EU "once-only" principle, OGCIO maintains a centralized registry of Public Service Body (PSB) APIs alongside REST/JSON design, authentication, and versioning guidelines. This layer treats JSON not merely as a passive export format, but as the live transactional fabric connecting civil-service systems.
3. **Public Service Data Strategy 2030:** Published in late 2026, Ireland’s *Public Service Data Strategy 2030* elevates API-first design into an overarching governance mandate. Specifically, it proposes a **National Public Service Data Infrastructure (NPSDI)** built on standardized APIs, common identifiers, and cross-agency logging, while explicitly tying data governance to the *Guidelines for the Responsible Use of AI in Public Service*—requiring public datasets to be structured, provenance-tracked, and machine-accessible for safe algorithmic consumption.

On paper, these three pillars position Ireland as an advanced adopter of REST/JSON public infrastructure. However, evaluating a state’s transparency architecture requires looking beyond what ministries proactively showcase on developer portals to examine how they serialize records when compelled by statutory access requests.

---

## 2. The Section 8 Paradox: Why Reactive FOI Disclosure Logs Lag Behind Proactive Open Data

Under Section 8 of Ireland’s *Freedom of Information Act 2014*, every FOI body is legally obligated to maintain and publish a publication scheme—routinely operationalized through quarterly or annual **FOI disclosure logs** listing non-personal requests received, decision outcomes (granted, part-granted, refused), and brief descriptions of the records sought. In principle, Section 8 disclosure logs are ideal candidates for standardized JSON feeds: their fields are highly uniform across every government department, and exposing them via a shared schema would allow citizens, journalists, and researchers to track transparency patterns nationwide.

In practice, however, Ireland’s Section 8 landscape reveals a sharp disconnect between central API policy and departmental execution:

### 2.1 Isolated JSON Adoption vs. Spreadsheet and PDF Silos
* **Pockets of Native JSON Compliance (e.g., DAFM):** A small subset of departments treat FOI disclosure logs as structured open data. Notably, the Department of Agriculture, Food and the Marine (DAFM) publishes its FOI disclosure logs directly in **JSON alongside CSV and XLSX** on both `data.gov.ie` and its dedicated open-data portal (`opendata.agriculture.gov.ie`), enabling automated ingestion without manual table extraction.
* **The Spreadsheet and PDF Majority:** Across most other ministries and local authorities—such as the Department of Education, the Department of Health, and major municipal councils—Section 8 logs are published on `gov.ie` or local authority websites as static **PDF documents, Excel workbooks (`.xlsx`), or unlinked CSV tables**. Even when CSV files are uploaded to `data.gov.ie`, inconsistent column headers, merged cells, and missing CKAN Datastore activation prevent uniform cross-departmental querying.
* **Absence of a Centralized Intake or Tracking API:** Unlike the U.S. federal `FOIA.gov` Interoperability API—which defines a standardized JSON `POST` payload for routing requests across agencies—or civic middleware like `Alaveteli` (where every request thread exposes a `.json` representation), the Government of Ireland operates no unified intake API or live status endpoint. Requesters must submit applications via disparate departmental email addresses or web forms, and internal case tracking remains locked inside siloed departmental systems.

### 2.2 Structural Causes of the Disconnect
This divergence—which we term the **Section 8 Paradox**—stems from an institutional split inside Irish public administration:
1. **Organizational Siloing:** Proactive open-data portals and the *PSB API Catalogue* are driven by **digital transformation, ICT, and statistical teams** aligned with OGCIO standards. By contrast, FOI administration sits within **corporate governance, legal, or secretariat units** whose primary mandate is statutory deadline compliance (20 working days under Section 13) rather than data engineering.
2. **Legacy Case-Management Exports:** Many departmental FOI units track requests using legacy case-management databases, SharePoint lists, or desktop spreadsheets designed to export human-readable quarterly tables for `gov.ie` web editors, rather than generating schema-validated JSON artifacts.
3. **Unstructured Responsive Records:** Even where a department logs request metadata in JSON, the underlying records released to requesters are almost universally compiled into multi-page, often rasterized PDF bundles—leaving the substantive evidentiary layer inaccessible to lightweight local indexing tools without secondary OCR and transcript extraction.

---

## 3. Epistemic & Technical Blind Spots: Assessing Departmental Readiness for AI-Ready Data and JSON-RPC / MCP Interfaces

The publication of *Public Service Data Strategy 2030* alongside Ireland’s *Guidelines for the Responsible Use of AI in Public Service* introduces a critical new tension into this administrative divide. Both policy frameworks explicitly call for **AI-ready public datasets**—data structured with standardized schemas, clear provenance metadata, and API accessibility so that automated systems and Large Language Models (LLMs) can query public information reliably without hallucination.

Yet when evaluated through the architectural distinction between **passive JSON data at rest** and **active JSON-RPC execution protocols** (such as the Model Context Protocol, MCP), three specific epistemic blind spots emerge across government departments:

### 3.1 Conflating File Uploads with Machine-Readable Interoperability
Internal compliance reporting frequently treats uploading an `.xlsx` workbook or an unvalidated `.csv` file to `data.gov.ie` as fulfilling "open data" obligations. However, for downstream automated pipelines—and particularly for edge-safe indexing architectures like SQLite FTS5 + `u64` bitmask compilers—inconsistent date formats, free-text exemption descriptions, and missing unique identifiers render these files fragile. Without a canonical JSON Schema governing Section 8 logs and proactive disclosures, cross-departmental aggregation requires brittle, per-ministry custom parsers.

### 3.2 Unpreparedness for Agentic and JSON-RPC Aggregation Layers
Modern AI workflows increasingly rely on **MCP servers** communicating over **JSON-RPC 2.0** (`tools/call`, `resources/read`) to federate queries across heterogeneous data sources in real time. If an external researcher or an internal civil-service AI assistant attempts to wrap Irish public-sector endpoints inside an MCP aggregation layer:
* **Proactive Endpoints Succeed:** CKAN Action API v3 endpoints on `data.gov.ie` and registered REST/JSON endpoints in OGCIO’s *PSB API Catalogue* map cleanly onto MCP resource and tool definitions.
* **FOI & Governance Endpoints Fail:** Because Section 8 logs, statutory review decisions (Office of the Information Commissioner), and internal policy circulars remain trapped in unstructured HTML pages or PDF attachments on `gov.ie`, an MCP server cannot query them deterministically without introducing noisy, unverified scraping layers.

### 3.3 The Provenance and Auditability Gap in AI-Assisted FOI Processing
As departments explore internal AI tools to assist with records search, redaction, or duplication detection under the *Guidelines for the Responsible Use of AI*, a secondary governance risk arises. If departmental units adopt proprietary AI wrappers without first establishing **tamper-evident, plain-text/JSON provenance logs** (tracking which records were searched, what exemption clauses were applied, and SHA-256 verification receipts for released transcripts), algorithmic triage risks obscuring administrative accountability rather than enhancing transparency.

Testing whether Irish departments recognize these architectural gaps—or whether "JSON and AI readiness" remains purely aspirational rhetoric inside central strategy papers—requires moving from external observation to direct documentary inquiry.

---

## 4. A Comparative FOI Probing Strategy: Multi-Tiered Request Templates Under Ireland’s Freedom of Information Act 2014

Unlike residency-gated statutes such as Canada’s *Access to Information Act* or New Zealand’s *Official Information Act 1982*, Ireland’s **Freedom of Information Act 2014** grants **universal requester standing**: any person, regardless of nationality or residence, may submit a non-personal FOI request directly to an Irish public body with **€0 upfront application fees** (fees apply only if search and retrieval exceed statutory thresholds, making tightly scoped, metadata-focused requests cost-free).

To audit how Irish public bodies internally conceptualize JSON interoperability, Section 8 schema standardization, and AI/JSON-RPC readiness, we construct a **three-tier comparative probing strategy**. Each probe targets a distinct institutional layer using standardized, narrowly scoped requests that minimize search-and-retrieval hours while exposing internal technical understanding.

### 4.1 Probe Tier A: Central Architecture & Strategy Alignment (Target: DPER / OGCIO)
* **Institutional Objective:** Determine whether OGCIO and the Open Data Unit have issued any technical specifications, JSON schemas, or implementation roadmaps linking *Public Service Data Strategy 2030* and the *PSB API Catalogue* to Freedom of Information systems.
* **Ready-to-File Request Text:**
  > Pursuant to Section 12 of the Freedom of Information Act 2014, I request copies of the following records held by the Department / Office of the Government Chief Information Officer (OGCIO) covering the period from 1 January 2024 to the date of this request:
  > 1. Any technical standards, JSON Schema definitions, API specifications, or guidance circulars issued to Public Service Bodies regarding the machine-readable publication of Freedom of Information (FOI) disclosure logs under Section 8 of the Act.
  > 2. Any internal briefing notes, gap analyses, or working-group minutes assessing the integration of FOI case-management systems or Section 8 disclosure logs into the Public Service Data Catalogue (`datacatalogue.gov.ie`), the PSB API Catalogue, or the National Public Service Data Infrastructure (NPSDI) proposed under *Public Service Data Strategy 2030*.
  > 3. Any records evaluating the feasibility of a centralized or standardized FOI intake/tracking API across government departments.
  >
  > Under Section 17(4) of the Act, where these records exist in electronic form, I request that they be provided in their native machine-readable formats (such as `.json`, `.yaml`, `.csv`, or searchable `.pdf`).

### 4.2 Probe Tier B: Departmental FOI Operations & Schema Silos (Target: Line Departments, e.g., Agriculture vs. Health / Justice / Education)
* **Institutional Objective:** Contrast departments that already publish JSON disclosure logs (such as DAFM) against departments releasing only PDF/XLSX files to uncover why formats diverge and how internal FOI case-management databases export data.
* **Ready-to-File Request Text:**
  > Pursuant to Section 12 of the Freedom of Information Act 2014, I request copies of the following records held by the Department’s Freedom of Information Unit covering the period from 1 January 2024 to the date of this request:
  > 1. The database schema, data dictionary, or list of exportable field headers used by the Department’s internal FOI case-management system to generate quarterly or annual Section 8 FOI disclosure logs.
  > 2. Any Standard Operating Procedures (SOPs), internal manuals, or technical instructions governing the formatting, redaction, and publication of Section 8 disclosure logs on `gov.ie` or `data.gov.ie` (specifically any guidance addressing CSV, JSON, XLSX, or PDF formats).
  > 3. Any internal correspondence or assessments between the FOI Unit and the Department’s ICT / Open Data Liaison Officer regarding compliance with the *National Open Data Strategy 2023–2027* or *Public Service Data Strategy 2030* for FOI records.
  >
  > Under Section 17(4) of the Act, please provide electronic records in native machine-readable formats.

### 4.3 Probe Tier C: AI Readiness, Provenance & Agentic Interfaces (Target: Departmental Data Governance / AI Leads)
* **Institutional Objective:** Probe whether departmental AI leads understand the technical requirements of "AI-ready data" and structured tool protocols (such as JSON-RPC / MCP) when implementing the *Guidelines for the Responsible Use of AI in Public Service*.
* **Ready-to-File Request Text:**
  > Pursuant to Section 12 of the Freedom of Information Act 2014, I request copies of the following records created or received from 1 January 2025 to the date of this request:
  > 1. Any internal technical guidance, architectural assessments, or procurement specifications prepared in connection with the *Guidelines for the Responsible Use of AI in Public Service* or *Public Service Data Strategy 2030* that address structuring public records into JSON, APIs, or machine-readable schemas for automated or Large Language Model (LLM) retrieval.
  > 2. Any assessments, pilot evaluations, or security reviews concerning external or internal AI agents querying departmental datasets via structured RPC interfaces (including JSON-RPC or Model Context Protocol [MCP] servers).
  > 3. Any records defining cryptographic hashing, provenance logging, or audit-trail standards required when AI tools are used to search, classify, or prepare records for release under the Freedom of Information Act 2014.

### 4.4 Tactical Invocation of Section 17(4) (Electronic Form Delivery)
A critical legal lever embedded in all three probes is **Section 17(4) of the Freedom of Information Act 2014**, which obligates an FOI body—where records are held in electronic form—to give access in that electronic form unless doing so would be unreasonable or compromise security/integrity. Invoking Section 17(4) explicitly prevents departments from printing structured JSON schemas, database field dictionaries, or CSV/JSON templates to paper and scanning them back as flat PDFs—thereby testing both their legal compliance and their technical literacy in handling native structured formats.

---

## 5. Evaluation Rubric, Git Integration, and Research Directions

To transform responses from Probes A, B, and C into a reproducible empirical benchmark, returned records should be scored across four structural dimensions and ingested directly into the `federated-foi-nexus` repository architecture.

### 5.1 Four-Dimensional Departmental Readiness Rubric

| Evaluation Axis | Level 0: Document-Centric | Level 1: Tabular / Ad-Hoc | Level 2: Schema-Validated JSON | Level 3: Federated / Agent-Ready |
| :--- | :--- | :--- | :--- | :--- |
| **Section 8 Serialization** | Quarterly PDFs only; no structured metadata export. | Unvalidated `.xlsx` or `.csv` uploads with inconsistent headers. | Automated `.json` + `.csv` feeds with documented field dictionaries (e.g., DAFM). | Standardized cross-departmental JSON Schema with live CKAN Datastore / REST API. |
| **OGCIO / Strategy 2030 Alignment** | FOI unit operates independently of ICT/Open Data teams. | Awareness of *National Open Data Strategy*, but no FOI integration roadmap. | Formal liaison between FOI Unit and Open Data Officer; cataloged metadata. | Full integration into NPSDI and *PSB API Catalogue* with shared identifiers. |
| **Section 17(4) Delivery Compliance** | Electronic records converted to rasterized PDF scans. | Native spreadsheets provided, but schema/dictionary missing. | Native `.json`/`.csv` schemas and data dictionaries delivered intact. | Machine-readable disclosures accompanied by SHA-256 provenance manifests. |
| **AI & JSON-RPC Readiness** | "AI readiness" treated purely as policy prose without data engineering. | Internal keyword search tools; no structured provenance logging. | Documented metadata standards for LLM grounding under AI Guidelines. | Read-only structured query adapters (e.g., local MCP / JSON-RPC) with audit trails. |

### 5.2 Integrating Irish Filings into `federated-foi-nexus`
Because Ireland’s *Freedom of Information Act 2014* permits universal standing without requiring a domestic proxy, Irish filings serve as an ideal **open-standing anchor node** (`standing: open_standing`, `iso: IE`) within `federated-foi-nexus`:
* **Declarative Manifest Tracking (`manifests/requests/ie/`):** Each probe is logged as a lightweight YAML/JSON manifest tracking the target body, statutory 20-working-day deadline (Section 13), internal review deadline (Section 21), and Office of the Information Commissioner (OIC) appeal window (Section 22).
* **Bilateral EU Cross-Walks:** Where Irish departments hold records touching European Union data governance (such as EU High-Value Dataset implementation or cross-border GDPR enforcement), Irish manifests link directly to mirror filings on `AskTheEU` (Alaveteli JSON feeds) and Dutch CKAN endpoints (`data.overheid.nl`).
* **Local SQLite FTS5 + `u64` Bitmask Compilation:** Returned data dictionaries, SOPs, and decision letters are extracted into verified plain-text transcripts (`transcripts/ie/`), hashed (`SHA-256`), and compiled via `tools/build_index.py` so edge auditors can query Departmental Readiness scores offline on ARM64/Termux devices.

### 5.3 Future Research Directions
1. **Cross-Departmental Section 8 Schema Harmonization:** Propose a unified `ie-foi-section8-v1.json` schema modeled on DAFM’s existing JSON structure and mapped to DCAT-AP, demonstrating how all Irish departments could publish interoperable disclosure feeds with minimal engineering overhead.
2. **Automated Section 17(4) Format Auditing:** Measure the empirical rate at which Irish public bodies honor Section 17(4) requests for native electronic formats versus defaulting to flattened PDF exports.
3. **Reference Local MCP Adapter for `data.gov.ie` + FOI Transcripts:** Build a read-only Python `stdio` MCP server bridging live CKAN Action API v3 queries on `data.gov.ie` with offline compiled SQLite FTS5 FOI transcripts, testing whether structured JSON schemas measurably reduce LLM citation errors in administrative law research.

---

## Conclusion

The Government of Ireland’s *Public Service Data Strategy 2030* and OGCIO’s *PSB API Catalogue* reflect a sophisticated architectural commitment to REST/JSON interoperability, shared reference identifiers, and AI-ready public data. Yet the **Section 8 Paradox** demonstrates that top-down API ambition does not automatically permeate statutory transparency workflows: while proactive service portals speak fluent JSON, reactive FOI disclosure logs remain largely trapped in departmental spreadsheet and PDF silos. By leveraging Ireland’s open-standing *Freedom of Information Act 2014* and Section 17(4) electronic-delivery rights through the three-tier probing strategy outlined in this preprint, researchers can move beyond surface-level policy rhetoric to empirically map—and ultimately help standardize—the state’s actual machine-readable readiness.

---

## References

* Department of Agriculture, Food and the Marine. (2026). *DAFM Freedom of Information disclosure logs* [Data set]. Government of Ireland Open Data Portal. https://agriculture.gov.ie
* Department of Public Expenditure, Infrastructure, Public Service Reform and Digitalisation. (2023). *National Open Data Strategy 2023–2027*. Government of Ireland. https://www.gov.ie
* Department of Public Expenditure, Infrastructure, Public Service Reform and Digitalisation. (2025). *Guidelines for the responsible use of artificial intelligence in the public service*. Government of Ireland. https://www.gov.ie
* Department of Public Expenditure, Infrastructure, Public Service Reform and Digitalisation. (2026). *Public Service Data Strategy 2030*. Government of Ireland. https://www.gov.ie
* Directive (EU) 2019/1024 of the European Parliament and of the Council of 20 June 2019 on open data and the re-use of public sector information. *Official Journal of the European Union*, *L 172*, 56–83. https://europa.eu
* Freedom of Information Act 2014, No. 30 of 2014 (Ir.). https://irishstatutebook.ie
* Hedling, B. S. (2026). *federated-foi-nexus* [Computer software]. GitHub. https://github.com
* Office of the Government Chief Information Officer. (2026). *Public Service Data Catalogue & PSB API Catalogue*. Government of Ireland. https://datacatalogue.gov.ie
* Open Data Unit. (2026). *Data.gov.ie developer resources & CKAN Action API v3* [Computer software documentation]. Government of Ireland. https://data.gov.ie

