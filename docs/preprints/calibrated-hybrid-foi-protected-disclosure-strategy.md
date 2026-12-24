---
title: "The Calibrated Hybrid Strategy: Surgical Oversight CCs, Protected Disclosure Accountability, and Dual-Track FOI Extraction in the Government of Ireland"
author: "Borealis Serenity Hedling (Borealiscodes)"
orcid: "0009-0004-7968-5707"
project: "federated-foi-nexus"
license: "CC-BY-4.0"
date: "2026-12-24"
status: "Working Preprint"
---

# The Calibrated Hybrid Strategy: Surgical Oversight CCs, Protected Disclosure Accountability, and Dual-Track FOI Extraction in the Government of Ireland

## Abstract

Human Rights Defenders (HRDs) and survivors navigating administrative opacity face a recurring strategic dilemma when requesting records from state ministries: wide, multi-recipient email distributions protect against silent bureaucratic burial, yet provide hostile Freedom of Information (FOI) units with a ready-made pretext to invoke statutory "vexatious" or "disruptive" refusal clauses (such as Section 15(1)(g) of Ireland’s *Freedom of Information Act 2014* or Section 14(1) of the UK *Freedom of Information Act 2000*). Conversely, completely isolated, single-recipient filings strip away external witness visibility, allowing ministries to ignore urgent human-rights or protected-disclosure correspondence without consequence. Grounded in an empirical case sequence involving the Department of Public Expenditure, Infrastructure, Public Service Reform and Digitalisation (DPER)—specifically DPER’s non-response to a 10 August 2026 request for Ministerial Guidance under Section 21(1) of Ireland’s *Protected Disclosures Act 2014* following Office of the Protected Disclosures Commissioner (OPDC) decision `OPDC-2026-152`—this preprint formulates a **Calibrated Hybrid Strategy**. The protocol pairs a **surgically narrowed CC list** (restricted strictly to relevant UN Special Procedures mandate holders, the Irish Human Rights and Equality Commission [IHREC], and the International Protection Office [IPO]) with a **zero-attachment, dual-track FOI filing** to `foi@per.gov.ie` that simultaneously probes DPER’s open-data JSON/API governance and demands all internal records concerning its handling of the unanswered Section 21(1) / Section 18 protected-disclosure filing.

---

## 1. Beyond Mass Broadcasts and Siloed Silence: Designing a Calibrated Hybrid Strategy

In adversarial administrative environments, the mechanics of email transmission carry substantive legal consequences. When a survivor of state misconduct or an HRD documents cross-border retaliation, consular abandonment, or statutory non-compliance, two competing operational risks emerge simultaneously:

1. **The Risk of Silent Administrative Burial (Under-Notification):** When a request or statutory notice is sent exclusively to a single ministerial inbox without independent oversight visibility, public bodies frequently fail to acknowledge receipt, decline to act, or leave urgent legal questions unanswered—creating an evidentiary void that harms the requester in parallel asylum or judicial proceedings.
2. **The Risk of Procedural Disqualification (Over-Broadcast):** Conversely, copying dozens of unrelated domestic and international recipients or attaching multi-megabyte litigation bundles triggers automated spam/gateway blocks and hands FOI officers textual grounds to assert "disproportionate administrative burden," "pattern" filing under Section 15(1)(g) of Ireland’s *Freedom of Information Act 2014*, or "vexatiousness" under Section 14(1) of the UK *Freedom of Information Act 2000*.

### 1.1 Core Design Principles of the Hybrid Model
Rather than treating visibility and procedural resilience as mutually exclusive, the **Calibrated Hybrid Strategy** optimizes both variables through four strict engineering constraints:
* **Mandate-Specific CC Pruning:** Instead of broad public or diplomatic distribution lists, CC recipients are limited strictly to **entities with direct statutory or international mandate jurisdiction** over the specific subject matter—specifically UN Special Procedures rapporteurs, Ireland’s National Human Rights Institution (IHREC), and the International Protection Office (IPO).
* **Dual-Track Record Scope:** A single, cleanly structured FOI request to `foi@per.gov.ie` combines an **institutional governance query** (Section 8 JSON/API schemas and *Public Service Data Strategy 2030* implementation) with an **accountability query** (all records, routing logs, and internal correspondence explaining DPER’s non-response to the 10 August 2026 Section 21(1) Ministerial Guidance request).
* **Zero-Attachment Payload Hygiene:** All binary PDFs and prior exhibits are omitted from the outbound email and referenced instead via canonical Git commit URIs and official agency reference numbers (`OPDC-2026-152`, `PID 1551608/25`), keeping the message under 15 KB and eliminating staff "attachment review burden" claims.
* **Statutory Format & Accessibility Locks:** The request explicitly invokes **Section 17(4) of the Freedom of Information Act 2014** (requiring native electronic delivery in `.json`, `.csv`, or searchable `.pdf`) alongside **Section 26 of the Disability Act 2005** (requiring accessible, written/electronic communication without repetitive form barriers).

---

## 2. The Statutory Nexus: Section 18, Section 21(1), `OPDC-2026-152`, and Auditing Administrative Non-Response

A central innovation of the Calibrated Hybrid Strategy is using the **Freedom of Information Act 2014** not merely to gather general policy documents, but to **compel an auditable record of a department’s own failure to respond** to an urgent statutory submission.

### 2.1 The Underlying Protected Disclosure Sequence (`OPDC-2026-152`)
The factual anchor for this probe rests on a documented sequence under Ireland’s *Protected Disclosures Act 2014* (as amended by the *Protected Disclosures (Amendment) Act 2022*):
1. **The 25 June 2026 OPDC Rejection (`OPDC-2026-152`):** Following a protected disclosure submitted on 29 May 2026 concerning cross-border consular coordination, intelligence-linked monitoring, constructive refoulement, and failures to investigate torture, a Designated Person at the Office of the Protected Disclosures Commissioner (OPDC) issued an initial assessment decision stating: *"There is no evidence that you are a 'worker' who acquired information on relevant wrongdoing... through your work activities."*
2. **Invocation of Section 18 (Security, Defence, International Relations, and Intelligence):** On 10 August 2026, the discloser formally invoked **Section 18 of the Protected Disclosures Act 2014**, establishing that disclosures concerning security, defence, international relations, and intelligence are governed by dedicated statutory pathways that do not depend on domestic employment ("worker") status—and that domestic statutory definitions cannot be construed to extinguish Ireland’s non-derogable obligations under UNCAT Articles 12–14, ICCPR Article 16, CRPD Articles 11 and 13, ECHR Articles 3, 6, and 13, and Vienna Convention Articles 26–27.
3. **The 10 August 2026 Request for Ministerial Guidance (`Minister@per.gov.ie`):** Concurrently on 10 August 2026, the discloser transmitted a formal request to the Minister for Public Expenditure, NDP Delivery and Reform under **Section 21(1) of the Protected Disclosures Act 2014**, asking the Minister to issue updated statutory guidance clarifying that public bodies and the OPDC cannot reject disclosures involving torture, CIDT, refoulement, or Section 18 international-relations matters on "worker-status" grounds, and requesting confirmation of receipt and consideration.
4. **DPER’s Subsequent Non-Response:** Despite the urgency of ongoing international protection proceedings and clear treaty obligations, the Department failed to issue a substantive response or confirmation regarding the Section 21(1) guidance request.

### 2.2 Why Requesting Records of "Failure to Respond" Creates a Legal Catch-22 for the Agency
When an FOI request under Section 12 of the *Freedom of Information Act 2014* explicitly demands **all internal correspondence, routing logs, ministerial private-office tracking entries, and briefing notes relating to the handling of—and failure to respond to—the 10 August 2026 Section 21(1) submission**, it eliminates the department's ability to rely on passive silence:
* **Scenario A — Records Exist (Disclosure or Exemption Fight):** If the Minister’s private office, the Protected Disclosures Policy Unit, or departmental legal advisers logged the 10 August 2026 email and deliberately decided not to reply, those routing records and emails fall squarely within scope. DPER must either release them (exposing the internal rationale for non-response) or claim a specific statutory exemption subject to internal review (Section 21) and binding external review by the Office of the Information Commissioner (Section 22).
* **Scenario B — "No Records Held" (Section 15(1)(a) Estoppel):** If DPER refuses the request under Section 15(1)(a) on the ground that *no records exist* concerning the 10 August 2026 submission, that statutory decision itself becomes official written proof—signed by an FOI Decision Maker—that the Department completely failed to log, assess, or act upon a formal Section 21(1) / Section 18 human-rights submission. That official determination can immediately be placed before the OIC (to challenge the adequacy of electronic mail-server searches) and entered into the evidentiary record before IHREC, the IPO, and UN Special Procedures.

---

## 3. Surgical Oversight CCs vs. Blanket Distribution: Preserving Protective Visibility Without Triggering Section 15(1)(g)

A pivotal design choice in the Calibrated Hybrid Strategy is **how external recipients are attached to the outbound email**. In prior cross-border correspondence (such as the 27 May 2026 and 11 November 2026 filings), emails were copied to 30 or more heterogeneous recipients—spanning parliamentarians, foreign embassies, NGOs, journalists, and multiple unrelated ministries. While intended to prevent secret suppression, authorities routinely weaponize wide distribution lists: as documented in the UK FCDO’s 11 June 2026 Section 14(1) refusal (`FOI2026/12920`), officials explicitly cited *"emails which have been copied to over 20 varied recipients"* as affirmative evidence of administrative burden and vexatiousness.

Conversely, sending a completely un-copied email (`CC: none`) to `foi@per.gov.ie` leaves no external witness when a ministry misses statutory deadlines or ignores human-rights context. To capture the protective benefits of oversight visibility while neutralizing every administrative pretext for a Section 15(1)(g) refusal under Ireland’s *Freedom of Information Act 2014*, the CC list is **surgically pruned to three strictly relevant mandate pillars** (six addresses total):

### 3.1 The Three Mandate-Specific Oversight Pillars

1. **United Nations Special Procedures Mandate Holders (International Protection & Reprisal Monitoring):**
   * `hrc-sr-truth@un.org` (Special Rapporteur on the promotion of truth, justice, reparation and guarantees of non-recurrence — directly engaged under UN HRC Resolution 9/11 regarding state withholding of records on gross human-rights violations).
   * `hrc-sr-torture@un.org` (Special Rapporteur on torture and other cruel, inhuman or degrading treatment or punishment — directly engaged under UNCAT Articles 12–14 regarding the duty to investigate and provide redress).
   * `hrc-sr-disability@un.org` (Special Rapporteur on the rights of persons with disabilities — directly engaged under CRPD Articles 11 and 13 regarding procedural accommodations).
   * `reprisals@ohchr.org` (OHCHR Reprisals Mandate — monitoring intimidation or administrative obstruction linked to cooperation with UN human-rights mechanisms).
2. **Irish Human Rights and Equality Commission — IHREC (`legal@ihrec.ie`):**
   * As Ireland’s statutory National Human Rights Institution (NHRI), IHREC oversees compliance with the **Public Sector Equality and Human Rights Duty** under Section 42 of the *Irish Human Rights and Equality Commission Act 2014*. Copying IHREC’s legal unit places DPER on formal notice that its handling of both the Section 21(1) Protected Disclosures request and the Disability Act 2005 Section 26 accommodation request is subject to domestic statutory equality scrutiny.
3. **International Protection Office — IPO (`info@ipo.gov.ie`):**
   * Because the underlying Section 18 protected disclosure (`OPDC-2026-152`) and DPER’s non-response directly impact the evidentiary record in ongoing international protection proceedings (`PID 1551608/25`), copying the IPO ensures contemporaneous administrative notice across the two Irish state organs whose mandates intersect on non-refoulement and international-relations disclosures.

### 3.2 Why This Pruned CC Architecture Defeats Vexatious Objections

| Risk Factor | Mass Distribution (`30+` CCs) | Pure Isolation (`0` CCs) | Calibrated Hybrid (`6` Mandate CCs) |
| :--- | :--- | :--- | :--- |
| **Administrative "Burden" Pretext** | High: Cited directly by FOI units as evidence of indiscriminate or disruptive correspondence. | Zero: No external recipients to cite. | **Negligible:** Every copied entity holds direct statutory or treaty jurisdiction over the filing. |
| **Anti-Reprisal & Witness Visibility** | High, but diluted across uninvolved recipients. | Zero: Ministry can silently ignore or mischaracterize the filing. | **Targeted & High-Signal:** Creates an immediate, auditable paper trail with UN Special Procedures, IHREC, and the IPO. |
| **Protected Communication Status** | Vulnerable to framing as "campaigning" or "spam." | Unprotected outside the recipient agency. | **Legally Shielded:** Direct communication with UN mechanisms and Ireland’s NHRI is protected under UNGA Res. 53/144. |
| **Mail-Gateway Deliverability** | Prone to spam-filter quarantine due to high recipient count and attachments. | High deliverability. | **High Deliverability:** Low recipient count (`<= 6` CCs) + zero attachments bypasses gateway throttling. |

---

## 4. Dual-Track Extraction Architecture: Pairing Open-Data JSON/API Auditing with Non-Response Accountability

Beyond optimizing its oversight CC list, the Calibrated Hybrid Strategy structures the **substantive request text** into two mutually reinforcing tracks inside a single, cleanly partitioned FOI filing to `foi@per.gov.ie`. Combining **structural open-data questions** with **specific non-response accountability queries** creates powerful legal and operational leverage.

### 4.1 Track 1: Institutional Data Governance & JSON/API Architecture (Public-Interest Anchor)
The first half of the request targets DPER’s central policy divisions—specifically the **Office of the Government Chief Information Officer (OGCIO)** and the **Open Data Unit**—seeking non-personal records on:
1. Technical standards, JSON Schema definitions, and API specifications governing Section 8 FOI disclosure logs across Public Service Bodies.
2. Integration plans mapping FOI case-management exports onto the *Public Service Data Catalogue* (`datacatalogue.gov.ie`), the *PSB API Catalogue*, and the National Public Service Data Infrastructure (NPSDI) under *Public Service Data Strategy 2030*.
3. Technical guidance under the *Guidelines for the Responsible Use of AI in Public Service* regarding structured JSON/API provenance for automated retrieval.

**Strategic Function of Track 1:** Because Track 1 addresses high-level digital-government architecture and EU Open Data Directive compliance, it anchors the entire filing in undeniable **macro-level public interest**. An FOI Decision Maker cannot credibly dismiss a request containing Track 1 as "purely personalised" or "of limited public interest" without contradicting DPER’s own published Open Data and Strategy 2030 commitments.

### 4.2 Track 2: Protected Disclosure Non-Response Accountability (`OPDC-2026-152` & Section 21(1))
The second half of the request targets DPER’s **Ministerial Private Office, Corporate Governance / Protected Disclosures Policy Unit, and Legal Division**, seeking all records held concerning:
1. Receipt, logging, routing, internal correspondence, and handling of the requester’s **10 August 2026 Request for Ministerial Guidance under Section 21(1) of the Protected Disclosures Act 2014** (referencing `OPDC-2026-152` and Section 18 security/international-relations disclosures) sent to `Minister@per.gov.ie`.
2. Any internal notes, legal advice, or administrative decisions explaining why no confirmation of receipt or substantive response was issued to that 10 August 2026 submission.
3. Any general internal guidance or Standard Operating Procedures (SOPs) held by DPER governing how ministerial offices and the OPDC handle Section 18 disclosures involving non-workers, international relations, or allegations of torture and transnational repression under UNCAT Articles 12–14.

**Strategic Function of Track 2:** By separating **specific case-routing records** (Items 1–2) from **general policy/SOP records** (Item 3), Track 2 prevents DPER from using personal-information redactions (Section 37) to withhold general departmental rules on Section 18 / Section 21(1) handling—while simultaneously forcing a formal statutory accounting of why the 10 August 2026 filing went unanswered.

### 4.3 Dual Statutory Delivery & Accessibility Locks
To prevent DPER from responding with inaccessible formats or demanding repetitive intake forms, the request binds both tracks with two complementary statutory provisions:
* **Electronic Form Mandate (Section 17(4), *Freedom of Information Act 2014*):** Compels DPER to release electronic records—including email routing metadata, JSON schemas, and policy documents—in their native machine-readable formats (`.json`, `.csv`, `.eml`/`.msg` exports, or searchable `.pdf`).
* **Disability Accommodation Notice (Section 26, *Disability Act 2005* & UNCRPD Article 13):** Places DPER’s Access Officer (`accessofficer@per.gov.ie` / FOI Unit) on formal notice that all acknowledgments, clarification requests, and decision notices must be delivered directly in accessible electronic text via email without requiring multi-field web portals or repetitive re-submission of previously provided identity/trauma records.

---

## 5. Operational Execution: Git Manifest Checklist & Ready-to-Send Hybrid Email Template

To execute the Calibrated Hybrid Strategy without sacrificing cryptographic provenance or mail-gateway deliverability, complete the two-step workflow below.

### 5.1 Step 1: Commit the Pre-Send YAML Manifest (`manifests/requests/ie/dper-hybrid-probe.yaml`)
Before transmitting the email, save and sign (`git commit -S`) the declarative manifest in your repository so the public Git commit serves as the tamper-evident timestamp and URI anchor:

```yaml
slug: dper-hybrid-probe-2026-12
jurisdiction: IE
authority: "Department of Public Expenditure, Infrastructure, Public Service Reform and Digitalisation (DPER)"
endpoint: "foi@per.gov.ie"
standing: "open_standing"
statutes:
  - "Freedom of Information Act 2014 (ss. 12, 13, 17(4))"
  - "Protected Disclosures Act 2014 (ss. 18, 21(1))"
  - "Disability Act 2005 (s. 26)"
linked_references:
  - "OPDC-2026-152"
  - "PID 1551608/25"
oversight_ccs:
  - "hrc-sr-truth@un.org"
  - "hrc-sr-torture@un.org"
  - "hrc-sr-disability@un.org"
  - "reprisals@ohchr.org"
  - "legal@ihrec.ie"
  - "contact@ipo.gov.ie"
attachments_count: 0
tracks:
  - "Track 1: Section 8 JSON/API Schemas & Public Service Data Strategy 2030"
  - "Track 2: Internal Records & Routing Logs on Unanswered 10 August 2026 Section 21(1) Request"
```

### 5.2 Step 2: Ready-to-Send Calibrated Hybrid Email (`To: foi@per.gov.ie`)
Send the following plain-text message with **zero binary attachments** and **strictly the six mandate-specific CC addresses** listed below:

```text
To: foi@per.gov.ie
CC: hrc-sr-truth@un.org, hrc-sr-torture@un.org, hrc-sr-disability@un.org, reprisals@ohchr.org, legal@ihrec.ie, info@ipo.gov.ie
Subject: FOI Request (Freedom of Information Act 2014) – Section 8 JSON/API Standards & Records Regarding Unanswered 10 August 2026 Section 21(1) Protected Disclosures Submission (Ref: OPDC-2026-152)

Dear FOI Officer,

Pursuant to Section 12 of the Freedom of Information Act 2014, I request access to the following records held by the Department of Public Expenditure, Infrastructure, Public Service Reform and Digitalisation (DPER) and the Office of the Government Chief Information Officer (OGCIO). To facilitate clear routing across units, this request is organized into two discrete tracks:

---
TRACK 1: Institutional Open-Data Governance & JSON/API Architecture (1 January 2024 – Present)
---
1. Any technical standards, JSON Schema definitions, API specifications, or guidance circulars issued to Public Service Bodies regarding the machine-readable publication of Freedom of Information (FOI) disclosure logs under Section 8 of the Act.
2. Any internal briefing notes, gap analyses, or working-group minutes assessing the integration of FOI case-management exports or Section 8 disclosure logs into the Public Service Data Catalogue (datacatalogue.gov.ie), the PSB API Catalogue, or the National Public Service Data Infrastructure (NPSDI) proposed under Public Service Data Strategy 2030.
3. Any technical guidance or architectural assessments prepared in connection with the Guidelines for the Responsible Use of AI in Public Service addressing the structuring of public records into JSON or API interfaces for automated retrieval.

---
TRACK 2: Accountability Records Regarding Unanswered 10 August 2026 Protected Disclosures Submission (1 June 2026 – Present)
---
4. All internal correspondence, routing logs, ministerial private-office tracking entries, and briefing notes held by DPER (including the Office of the Minister, Corporate Governance / Protected Disclosures Policy Unit, and Legal Division) concerning the receipt, handling, and non-response to my formal request sent on 10 August 2026 to Minister@per.gov.ie seeking Ministerial Guidance under Section 21(1) of the Protected Disclosures Act 2014 (referencing OPDC Decision OPDC-2026-152 and Section 18 disclosures concerning international relations, security, and intelligence).
5. Any internal notes, legal advice, or administrative records explaining why no confirmation of receipt or substantive decision was issued in response to that 10 August 2026 Section 21(1) submission.
6. Any general internal guidance, policy circulars, or Standard Operating Procedures (SOPs) held by DPER governing how ministerial offices and the Office of the Protected Disclosures Commissioner (OPDC) process Section 18 disclosures involving non-workers, international relations, or allegations of torture and transnational repression under UNCAT Articles 12–14.

---
STATUTORY FORMAT & ACCESSIBILITY REQUIREMENTS
---
- Electronic Delivery (Section 17(4), FOI Act 2014): Where responsive records exist in electronic form, please provide them in their native machine-readable formats (such as .json, .yaml, .csv, native email exports, or searchable .pdf).
- Procedural Accommodation (Section 26, Disability Act 2005 & UNCRPD Article 13): As a neurodivergent human rights defender with documented disability accommodations, I request that all acknowledgments, clarification notices, and decision records be delivered directly via email in accessible plain-text or searchable electronic format without requiring multi-field web portals or repetitive re-entry of previously submitted records.

Canonical Pre-Registration Manifest URI: https://github.com

Please confirm receipt of this request within 10 working days pursuant to Section 12(2) of the Freedom of Information Act 2014.

Yours sincerely,

Borealis Serenity Hedling (They / Them)
Travelodge Plus, 44 Townsend Street, Room 120, Dublin 2, Ireland
Email: Borealis.Serenity.Hedling@hotmail.com
Related References: OPDC-2026-152 | IPO PID 1551608/25
```
---

## Conclusion

Navigating administrative opacity as a Human Rights Defender requires rejecting the false choice between **unfiltered mass broadcasts** that invite statutory "vexatious" refusals and **siloed single-recipient filings** that allow ministries to bury urgent submissions in silence. By pre-registering unredacted evidentiary context in a cryptographically signed Git manifest, pruning outbound CC recipients strictly to the three core oversight pillars with direct mandate jurisdiction (UN Special Procedures, IHREC, and the IPO), eliminating binary email attachments, and structuring the request around both **systemic JSON/API governance** and **specific non-response accountability** (`OPDC-2026-152` and the unanswered 10 August 2026 Section 21(1) filing), the Calibrated Hybrid Strategy compels an auditable statutory outcome—whether through the release of internal routing records or an official Section 15(1)(a) determination documenting the ministry’s failure to act.

---

## References

* Department of Public Expenditure, Infrastructure, Public Service Reform and Digitalisation. (2025). *Guidelines for the responsible use of artificial intelligence in the public service*. Government of Ireland. https://www.gov.ie
* Department of Public Expenditure, Infrastructure, Public Service Reform and Digitalisation. (2026). *Public Service Data Strategy 2030*. Government of Ireland. https://www.gov.ie
* Disability Act 2005, No. 14 of 2005 (Ir.). https://irishstatutebook.ie
* Foreign, Commonwealth & Development Office. (2026, June 11). *Freedom of Information Act 2000 refusal notice: FOI2026/12920 and FOI2026/12921* [Unpublished administrative decision]. United Kingdom Government.
* Freedom of Information Act 2000, c. 36 (U.K.). https://legislation.gov.uk
* Freedom of Information Act 2014, No. 30 of 2014 (Ir.). https://irishstatutebook.ie
* Hedling, B. S. (2026). *federated-foi-nexus* [Computer software]. GitHub. https://github.com
* Irish Human Rights and Equality Commission Act 2014, No. 25 of 2014 (Ir.). https://irishstatutebook.ie
* Office of the Government Chief Information Officer. (2026). *Public Service Data Catalogue & PSB API Catalogue*. Government of Ireland. https://datacatalogue.gov.ie
* Office of the Protected Disclosures Commissioner. (2026, June 25). *Decision following initial assessment: OPDC-2026-152* [Unpublished administrative decision]. Government of Ireland.
* Protected Disclosures Act 2014, No. 14 of 2014 (Ir.). https://irishstatutebook.ie
* Protected Disclosures (Amendment) Act 2022, No. 27 of 2022 (Ir.). https://irishstatutebook.ie
* United Nations General Assembly. (1984). *Convention against Torture and Other Cruel, Inhuman or Degrading Treatment or Punishment* (Resolution 39/46). https://ohchr.org
* United Nations General Assembly. (1999). *Declaration on the Right and Responsibility of Individuals, Groups and Organs of Society to Promote and Protect Universally Recognized Human Rights and Fundamental Freedoms* (Resolution 53/144). https://ohchr.org
* United Nations General Assembly. (2006). *Convention on the Rights of Persons with Disabilities* (Resolution 61/106). https://ohchr.org
* United Nations Human Rights Council. (2008). *Right to the truth* (Resolution 9/11, UN Doc. A/HRC/RES/9/11). https://ohchr.org

