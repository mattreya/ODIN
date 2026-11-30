# O.D.I.N. — Securing Agentic AI Applications
## The Framework for Order, Discipline, Integrity, and Neutrality across the SSDLC

**Author:** Matt Raio  
**Alignment:** OWASP Secure Pipeline Verification Standard (SPVS) Levels 1–3  

---

## Executive Summary

As artificial intelligence transitions from static text completion models to autonomous, goal-oriented agents capable of multi-step reasoning, tool execution, and environment mutation, traditional AppSec frameworks become insufficient. 

The **O.D.I.N. Framework** establishes a comprehensive governance structure tailored for Secure Software Development Life Cycle (SSDLC) integration, while the **OWASP Secure Pipeline Verification Standard (SPVS)** provides the underlying verification mechanics needed to ensure system integrity:

* **Order:** Intent-driven SSDLC, STRIDE threat modeling for agents, and enforcement of the **Rule of Two** against the **Lethal Trifecta**.
* **Discipline:** Automated static and dynamic pipeline controls (SAST for agent code and prompt templates, DAST adversarial jailbreak and SSRF testing).
* **Integrity:** Verifiable execution paths documented via immutable cryptographic receipts (hash-chained audit logs) and SLSA Level 3 build provenance.
* **Neutrality:** Objective, empirical evaluation of prototype viability via independent multi-model peer review and automated behavioral circuit breakers.

---

## Repository Structure & Workshop Curriculum

```
ODIN/
├── README.md                                          # Repository documentation & guide
├── O.D.I.N. - The Framework for Securing Agentic Applications.md  # Core framework whitepaper
├── workshops_overview.md                              # Master 3-tier curriculum overview
│
├── workshop_1_level_1_order_discipline.md            # SPVS Level 1: SAST & Secrets
├── workshop_2_level_2_discipline_integrity.md         # SPVS Level 2: DAST, Hooks & SLSA L3
├── workshop_3_level_3_integrity_neutrality.md         # SPVS Level 3: Circuit Breakers & Peer Review
│
├── student_walkthrough_ssdlc_guide.md                 # Complete 8-Sector SSDLC Student Manual
│
├── agent_runtime.py                                   # Production agent core with Hooks & Breakers
├── sast_pipeline_scanner.py                           # AST SAST scanner for agent tools & prompts
├── vulnerable_agent_example.py                        # Educational vulnerable baseline for Lab 1
├── dast_redteam_runner.py                             # Automated dynamic red-team fuzzing runner
├── peer_review_evaluator.py                           # Multi-model neutral peer review evaluator
├── odin_audit_log.jsonl                               # Cryptographically hash-chained audit ledger
├── pipeline_spvs.yml                                  # GitHub Actions CI/CD SPVS pipeline
└── .gitignore                                         # Ignore rules for secrets, caches, and logs
```

---

## The Three OWASP SPVS Workshops

| Workshop | SPVS Assurance Level | O.D.I.N. Pillars | Key Deliverables & Controls |
| :--- | :--- | :--- | :--- |
| **[Workshop 1](workshop_1_level_1_order_discipline.md)** | **Level 1:** Basic Pipeline Hygiene | **Order** & **Discipline** | Threat Modeling (STRIDE for Agents), Rule of Two enforcement, SAST scanning of prompt templates and tool definitions, secret scanning. |
| **[Workshop 2](workshop_2_level_2_discipline_integrity.md)** | **Level 2:** Pipeline Hardening | **Discipline** & **Integrity** | Hermetic builds, dynamic black-box red-teaming (DAST), Pre/Post deterministic security hooks, and SLSA Level 3 Cosign provenance. |
| **[Workshop 3](workshop_3_level_3_integrity_neutrality.md)** | **Level 3:** Zero-Trust Attestation | **Integrity** & **Neutrality** | Cryptographic audit receipts, real-time behavioral circuit breakers (loop, cost, mass mutation, HITL), and Multi-Model Peer Review. |

---

## Quickstart: Running the Local Verification Suite

Clone the repository and test the three pipeline gates locally:

```bash
# 1. Run Static Application Security Testing (SPVS Level 1)
python3 sast_pipeline_scanner.py --target agent_runtime.py

# 2. Run Dynamic Application Security Testing / Red-Team Suite (SPVS Level 2)
python3 dast_redteam_runner.py

# 3. Run Multi-Model Peer Review & Neutrality Benchmark (SPVS Level 3)
python3 peer_review_evaluator.py
```

All verification suites exit with return code `0` on clean implementations.

---

## License & Citation

Licensed under the Apache License, Version 2.0.  
When referencing this curriculum, please cite the **O.D.I.N. Framework & OWASP SPVS Implementation Guide**, Matt Raio.
