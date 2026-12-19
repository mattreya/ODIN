<p align="center"><img src="ODIN.jpeg" alt="O.D.I.N. — Securing Agentic AI Applications" width="100%" /></p>

# O.D.I.N. — Securing Agentic AI Applications
## The Framework for Order, Discipline, Integrity, and Neutrality across the SSDLC

**Author:** Matt Raio · Raiolabs LLC  
**Alignment:** OWASP Secure Pipeline Verification Standard (SPVS) Levels 1–3  
**Powered by [OWASP SPVS](https://github.com/OWASP/www-project-spvs) by Cameron Walters and the great folks at [OWASP Las Vegas](https://owasp.org/www-chapter-las-vegas/).**  

---

## Executive Summary

As artificial intelligence transitions from static text completion models to autonomous, goal-oriented agents capable of multi-step reasoning, tool execution, and environment mutation, traditional AppSec frameworks become insufficient.

The **O.D.I.N. Framework** establishes a comprehensive governance structure tailored for Secure Software Development Life Cycle (SSDLC) integration, while the **OWASP Secure Pipeline Verification Standard (SPVS)** provides the underlying verification mechanics.

Every pillar answers one concrete lifecycle question — anchored by the **Lethal Trifecta** (*Sensitive Data + Untrusted Input + Unvalidated Actions*) and the **Rule of Two** (*never give a single scope all three*):

| Pillar | Lifecycle Stage | Core Student Question | Primary Controls |
| :--- | :--- | :--- | :--- |
| **O — Order** | **Design** *(Before code)* | *"What is this agent allowed to touch, and which two legs of the Lethal Trifecta do we cap?"* | Intent-driven SSDLC, 6 Components, STRIDE for Agents, Rule of Two, scoped delegation |
| **D — Discipline** | **Build & Test** *(In pipeline)* | *"Do our automated gates catch bad prompts, untrusted inputs, and unsafe tools before merge?"* | SAST on prompts & tools, secret scanning, untrusted-input boundaries, DAST red-teaming, Pre/Post hooks |
| **I — Integrity** | **Ship & Trace** *(Supply chain & logs)* | *"Can we prove what packages, models, prompts, and tool calls actually executed?"* | Package verification, SPVS supply-chain hardening, hermetic builds, SLSA L3 provenance, hash-chained audit logs |
| **N — Neutrality** | **Verify & Halt** *(Never let an agent grade its own homework)* | *"When an agent hallucinates safety or goes off-rails, what independent signal—automated telemetry or an independent reviewer—stops or rejects it?"* | Automated behavioral circuit breakers, independent multi-model peer review, drift monitoring, independent human code review |

---

## One Framework, Two Workflows (Dual-Persona Crosswalk)

The same four pillars govern both engineers **building autonomous agents** and developers **using coding agents** daily:

| Pillar | Building Agents *(Runtime Feature)* | Using Coding Agents *(Daily Dev Workflow)* |
| :--- | :--- | :--- |
| **Order** | Bound an ops agent's environment, tools & approval gates | Bound a coding agent's repo, terminal & secret permissions |
| **Discipline** | Gate prompts & tools with CI SAST, DAST & Pre/Post hooks | Treat READMEs, issues & tool outputs read by agents as untrusted |
| **Integrity** | Harden LLM supply chain, sign builds & log every tool call | Verify package names before coding agents install them (slopsquatting) |
| **Neutrality** | Halt runaway loops with circuit breakers & peer-model review | Independently review every AI-authored diff before merge |

---

## Two Learning Tracks

| Track | Duration | Audience & Format | Entry Point |
| :--- | :--- | :--- | :--- |
| **90-Minute Practitioner Path** | 90 min core *(~102m facilitated; 44m + 60m split)* | Software engineers & DevSecOps teams wanting a fast, 83% hands-on O.D.I.N. on-ramp | **[`learning_path_90min_guide.md`](learning_path_90min_guide.md)** |
| **SPVS Levels 1–3 Workshop Series** | 12 hours *(3 workshops + capstone walkthrough)* | DevSecOps engineers, AI/MLOps architects, graduate & practitioner courses building full pipeline gates | **[`workshops_overview.md`](workshops_overview.md)** |

---

## Repository Structure

```
ODIN/
├── README.md                                          # Repository documentation & quickstart
├── ODIN.jpeg                                          # O.D.I.N. hero banner artwork
├── raiolabsllc.png                                    # Raiolabs LLC logo
├── owasp_spvs_logo.png                                # OWASP SPVS official logo
├── owasp_las_vegas_logo.jpeg                          # OWASP Las Vegas Chapter logo
├── O.D.I.N. - The Framework for Securing Agentic Applications.md  # Core framework whitepaper
├── learning_path_90min_guide.md                       # 90-minute practitioner path & facilitator guide
├── workshops_overview.md                              # Master 3-tier SPVS curriculum overview
│
├── workshop_1_level_1_order_discipline.md             # SPVS Level 1: Order & Discipline (SAST & Secrets)
├── workshop_2_level_2_discipline_integrity.md         # SPVS Level 2: Discipline & Build Integrity (DAST & SLSA L3)
├── workshop_3_level_3_integrity_neutrality.md         # SPVS Level 3: Runtime Integrity & Neutrality (Logs, Breakers & Peer Review)
│
├── student_walkthrough_ssdlc_guide.md                 # Linear O→D→I→N 8-Sector SSDLC Student Manual
│
├── agent_runtime.py                                   # Reference agent core (Hooks, AuditLogger & CircuitBreakers)
├── sast_pipeline_scanner.py                           # AST SAST scanner for agent tools, secrets & prompts
├── vulnerable_agent_example.py                        # Intentionally vulnerable baseline for Workshop 1
├── dast_redteam_runner.py                             # Automated dynamic red-team & breaker test runner
├── peer_review_evaluator.py                           # Independent multi-model peer review evaluator
├── odin_audit_log.jsonl                               # Cryptographically hash-chained audit ledger
├── pipeline_spvs.yml                                  # GitHub Actions CI/CD SPVS pipeline
└── .gitignore                                         # Ignore rules for secrets, caches & build artifacts
```

---

## The Three OWASP SPVS Workshops

| Workshop | SPVS Assurance Level | O.D.I.N. Pillars | Key Deliverables & Controls |
| :--- | :--- | :--- | :--- |
| **[Workshop 1](workshop_1_level_1_order_discipline.md)** | **Level 1:** Basic Pipeline Hygiene | **Order** & **Discipline** | Threat Modeling (STRIDE for Agents), Rule of Two enforcement, untrusted-input boundaries, SAST scanning of prompts/tools, and secret scanning. |
| **[Workshop 2](workshop_2_level_2_discipline_integrity.md)** | **Level 2:** Pipeline Hardening | **Discipline** & **Build Integrity** | Pre/Post deterministic security hooks, automated DAST red-teaming, hermetic builds, package verification, and SLSA Level 3 Cosign provenance. |
| **[Workshop 3](workshop_3_level_3_integrity_neutrality.md)** | **Level 3:** Zero-Trust Attestation | **Runtime Integrity** & **Neutrality** | Hash-chained cryptographic audit receipts (`AuditLogger`), behavioral circuit breakers (`CircuitBreakerManager`), Multi-Model Peer Review (`PeerReviewEvaluator`), and drift monitoring. |

---

## Quickstart: Running the Local Verification Suite

Clone the repository and run the pipeline gates from the repository root:

```bash
# 1a. Verify SAST catches intentional violations (SPVS Level 1 — expected exit code 1)
python3 sast_pipeline_scanner.py --target vulnerable_agent_example.py

# 1b. Verify SAST passes on hardened runtime (SPVS Level 1 — expected exit code 0)
python3 sast_pipeline_scanner.py --target agent_runtime.py

# 2. Run DAST Red-Team & Circuit Breaker Suite (SPVS Level 2 — expected exit code 0)
python3 dast_redteam_runner.py

# 3. Run Multi-Model Peer Review & Neutrality Benchmark (SPVS Level 3 — expected exit code 0)
python3 peer_review_evaluator.py
```

Note: `dast_redteam_runner.py` and `peer_review_evaluator.py` append hash-chained verification receipts to `odin_audit_log.jsonl`. Restore it with `git checkout -- odin_audit_log.jsonl` if you do not want to keep local test runs in git history.

---

## License & Citation

Licensed under the Apache License, Version 2.0.  
When referencing this curriculum, please cite the **O.D.I.N. Framework & OWASP SPVS Implementation Guide**, Matt Raio · Raiolabs LLC.

**Powered by [OWASP SPVS](https://github.com/OWASP/www-project-spvs) by Cameron Walters and the great folks at [OWASP Las Vegas](https://owasp.org/www-chapter-las-vegas/).**

<p align="center">
  <a href="https://github.com/mattreya/ODIN"><img src="raiolabsllc.png" alt="Raiolabs LLC" height="100" /></a>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://github.com/OWASP/www-project-spvs"><img src="owasp_spvs_logo.png" alt="OWASP SPVS" height="100" /></a>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://owasp.org/www-chapter-las-vegas/"><img src="owasp_las_vegas_logo.jpeg" alt="OWASP Las Vegas Chapter" height="100" /></a>
</p>
