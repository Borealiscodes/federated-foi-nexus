# 🌐📜 `federated-foi-nexus` · Survivor-Paced Conceptual Experiment

**A Git-based grassroots Freedom of Information (FOI) nexus, cross-jurisdictional mirror schema, and survivor-paced inquiry into universal standing and the Right to the Truth.**

`federated-foi-nexus` is a conceptual and technical research repository exploring why the legal ability to ask a government to release public records remains fragmented across national borders—and why access to information is still frequently conditioned on citizenship, residency, or national origin, even when the underlying state actions cross borders.

---

## 1. Epistemic Status: A Survivor-Paced Conceptual Experiment

**This repository is a survivor-paced conceptual experiment and research prototype, not a commercial SaaS platform or legal representation service.**

It was built at an unhurried, reversible pace out of direct lived friction with cross-border administrative opacity:
* **Litigation to Expand Standing in Canada:** Challenging the territorial and residency barriers embedded in Canada’s *Access to Information Act* (R.S.C., 1985, c. A-1) following an unlawful detainment, where non-resident requesters face statutory standing hurdles unless mediated through domestic representatives.
* **Parliamentary Petitioning in New Zealand:** Petitioning the New Zealand Parliament regarding standing and access barriers under the *Official Information Act 1982* (OIA) after facing coordinated smear campaigns and diplomatic backlash.

Rather than treating Freedom of Information merely as a domestic administrative convenience, this project asks a foundational structural question: **When state surveillance, detention, consular coordination, or transnational repression cross borders instantaneously, why does a survivor’s legal standing to request records stop at the border?**

---

## 2. Why Treaty Advocacy Matters Despite Non-Compliance and Procedural Dualism

A common realist objection argues that advocating for **universal requester standing** and a **binding international treaty on access to information as an independent human right** is futile because states routinely ignore existing human rights treaties. This project rejects that defeatism while remaining clear-eyed about legal mechanics:

1. **Normative & Evidentiary Value Despite State Non-Compliance:** Even when governments breach ratified obligations, codifying universal standing in international law establishes an explicit, auditable baseline. It shifts the burden of justification onto withholding states, strengthens domestic constitutional challenges, and anchors civil-society documentation in binding human-rights norms rather than discretionary administrative grace.
2. **The Hurdle of Procedural Dualism:** Even if a comprehensive global treaty on access to information were adopted tomorrow, **procedural dualism** would pose immediate domestic hurdles. In dualist legal systems (such as Canada, New Zealand, the United Kingdom, and India), international treaties do not automatically create self-executing rights in domestic courts or administrative tribunals until Parliament enacts implementing legislation. A grassroots technical nexus is therefore essential in the interim—bridging fragmented domestic statutes through cross-border mirror requests, domestic co-filer partnerships, and tamper-evident Git archives while long-term treaty and legislative reform proceeds.

---

## 3. The Missing Human-Rights Synthesis: Reading FOI Alongside UN Instruments

Domestic FOI offices and administrative tribunals routinely treat information requests as isolated clerical transactions, rarely interpreting domestic access statutes in conjunction with binding and foundational United Nations human-rights instruments:

* **UN Human Rights Council Resolution 9/11 (*Right to the Truth*, `A/HRC/RES/9/11`):** Recognizes the right of victims of gross human rights violations and serious violations of international humanitarian law—and their families and society as a whole—to know the truth regarding such events, including the identity of perpetrators and the causes, facts, and circumstances of violations. Withholding administrative or diplomatic records behind residency gates directly obstructs this right.
* **UN Convention against Torture and Other Cruel, Inhuman or Degrading Treatment or Punishment (*UNCAT*, Articles 12, 13, and 14):** Obligates States Parties to ensure prompt, impartial investigations, protect complainants and witnesses from ill-treatment or intimidation, and guarantee enforceable redress and full rehabilitation—obligations that become hollow if survivors are barred by national origin or residency from obtaining the very state records needed to prove unlawful detention or abuse.
* **UN Declaration on Human Rights Defenders (*Declaration on the Right and Responsibility of Individuals, Groups and Organs of Society to Promote and Protect Universally Recognized Human Rights and Fundamental Freedoms*, UNGA Resolution `53/144`, Articles 5, 6, and 9):** Explicitly affirms everyone’s right—individually and in association with others, at both national and international levels—to seek, obtain, receive, and hold information relating to all human rights and fundamental freedoms, and to publish and disseminate such information freely.

---

## 4. Technical Architecture: Grassroots Git Nexus & Hybrid Storage Hygiene

To connect researchers, survivors, and domestic co-filers without creating a centralized surveillance target or saturating low-storage ARM64/Termux devices, this repository uses a **Git-First, SQLite-Compiled** design:

### 4.1 Directory Layout & Hybrid Binary-Bloat Hygiene
* **`manifests/` (`< 2 MB`):** Plain-text YAML/JSON request manifests (`requests/<iso>/<slug>.yaml`) tracking target agencies, statutory deadlines, standing requirements (`open_standing` vs. `domestic_partner_needed`), and bilateral mirror links.
* **`transcripts/` (`< 3 MB`):** Extracted plain-text disclosures, appeal rulings, and SHA-256 verification receipts signed via `Ed25519` (`git commit -S`).
* **`corpus/pdfs/` (Sparse-Checked Binary Quarantine):** Raw PDF scans are isolated in `corpus/pdfs/` (`*.pdf binary` in `.gitattributes`). Mobile auditors skip binaries during clone and fetch single PDFs on demand, while large multi-volume archives (`> 250 MB`) are bundled into **Zenodo DOI deposits** or **GitHub Releases**.
* **`tools/` (`< 30 KB` stdlib):** Zero-dependency Python scripts (`build_index.py`) that compile repository manifests and transcripts into a local, offline **`SQLite FTS5`** search database paired with **`u64` ontological bitmasks** (`7-Boundary` & `Tonal Spiral Geometry` tags) for $O(N)$ bitwise filtering.

---

## 5. Edge-Safe Quickstart (`Termux` / ARM64 / Linux)

Auditors on storage-constrained devices clone only the lightweight text and metadata layers (`< 5 MB`), leaving `corpus/pdfs/` un-downloaded until needed:

```bash
# 1. Blobless sparse clone (skips corpus/pdfs/ automatically)
git clone --depth 1 --filter=blob:none --sparse git@github.com:Borealiscodes/federated-foi-nexus.git
cd federated-foi-nexus
git sparse-checkout set manifests transcripts tools

# 2. (Optional) Fetch a single specific PDF on demand
git sparse-checkout add corpus/pdfs/<target-record>.pdf

# 3. Compile local SQLite FTS5 + u64 bitmask search index
python3 tools/build_index.py
```

---

## 6. Roadmap

1. **Phase 1 — Declarative Mirror Schema (`manifests/`):** Define standardized YAML schemas linking open-standing mirror requests (U.S. FOIA, UK FOIA, Sweden, Estonia, *Alaveteli* / *MuckRock*) with residency-gated filings (Canada ATIA, New Zealand OIA, South Korea OIDA, India RTI).
2. **Phase 2 — Jurisprudential & Treaty Cross-Walk (`docs/`):** Document comparative legal arguments integrating *UN HRC Resolution 9/11*, *UNCAT Arts. 12–14*, and *UNGA Resolution 53/144* into domestic administrative appeals and parliamentary petitions.
3. **Phase 3 — Offline `SQLite FTS5` & `u64` Bitmask Compiler (`tools/build_index.py`):** Ship the zero-dependency Python stdlib indexer so any fork can rebuild a fast, searchable cross-border disclosure database offline.

---

## License & Provenance

* **Code & Indexing Scripts:** MIT License  
* **Preprints, Legal Cross-Walks & Schemas:** CC-BY-4.0  
* **Author:** Borealis Serenity Hedling (`Borealiscodes` · ORCID: `0009-0004-7968-5707`)
