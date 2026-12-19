<p align="center"><img src="ODIN.jpeg" alt="O.D.I.N. — Securing Agentic AI" width="100%" /></p>

# O.D.I.N. & OWASP SPVS Workshop Series: Curriculum Overview

## Course Architecture: Securing Agentic AI Applications Across the SSDLC

**Author & Course Architect:** Matt Raio  
**Framework:** O.D.I.N. (Order, Discipline, Integrity, Neutrality)  
**Standard:** OWASP Secure Pipeline Verification Standard (SPVS) v1.0  
**Powered by [OWASP SPVS](https://github.com/OWASP/www-project-spvs) by Cameron Walters and the great folks at [OWASP Las Vegas](https://owasp.org/www-chapter-las-vegas/).**  
**Target Audience:** DevSecOps Engineers, AI/MLOps Architects, Security Engineers, Graduate & Practitioner Students  

---

## Executive Curriculum Summary

As artificial intelligence shifts from passive text generation to autonomous, goal-oriented agents capable of recursive reasoning, tool execution, and environment mutation, traditional application security models fail. Securing agentic systems requires uniting architectural governance with deterministic pipeline verification and independent runtime oversight.

Every learning track in this repository anchors on **one lifecycle question per pillar** — ensuring learners always know *why* a control exists before implementing it:

| Pillar | Lifecycle Stage | Core Question | Boundary Rule |
| :--- | :--- | :--- | :--- |
| **O — Order** | **Design** *(Before code)* | *"What is this agent allowed to touch, and which two legs of the Lethal Trifecta do we cap?"* | Sets the architectural fence (6 Components, STRIDE, Rule of Two) |
| **D — Discipline** | **Build & Test** *(In pipeline)* | *"Do our automated gates catch bad prompts, untrusted inputs, and unsafe tools before merge?"* | Enforces static & dynamic gates (SAST, DAST, Pre/Post hooks) |
| **I — Integrity** | **Ship & Trace** *(Supply chain & logs)* | *"Can we prove what packages, models, prompts, and tool calls actually executed?"* | Produces tamper-proof evidence (**passive proof**: SLSA L3, hash-chained logs) |
| **N — Neutrality** | **Verify & Halt** *(Never let an agent grade its own homework)* | *"When an agent hallucinates safety or goes off-rails, what independent signal—automated telemetry or an independent reviewer—stops or rejects it?"* | Takes **active, independent action** (circuit breakers, multi-model peer review, drift monitoring, independent human review) |

```
┌──────────────────────────────────────────────────────────────────────────────────────────┐
│                              THE O.D.I.N. WORKSHOP MATRIX                                │
├─────────────────┬───────────────────────────┬─────────────────────┬──────────────────────┤
│ Track / Workshop│ OWASP SPVS Assurance      │ O.D.I.N. Pillar     │ Core Domain          │
├─────────────────┼───────────────────────────┼─────────────────────┼──────────────────────┤
│ **90-Min Path** │ Practitioner On-Ramp      │ **O → D → I → N**   │ 83% hands-on bridge  │
│                 │ (Core Concepts + 5 Labs)  │ (All 4 Pillars)     │ for builders & devs  │
├─────────────────┼───────────────────────────┼─────────────────────┼──────────────────────┤
│ **Workshop 1**  │ Level 1: Basic Pipeline   │ **O**rder &         │ SSDLC Intent, Threat │
│                 │ Security Hygiene          │ **D**iscipline      │ Modeling, SAST       │
├─────────────────┼───────────────────────────┼─────────────────────┼──────────────────────┤
│ **Workshop 2**  │ Level 2: Advanced         │ **D**iscipline &    │ DAST Red Team, Hooks │
│                 │ Pipeline Hardening        │ **Build I**ntegrity │ & SLSA L3 Provenance │
├─────────────────┼───────────────────────────┼─────────────────────┼──────────────────────┤
│ **Workshop 3**  │ Level 3: Comprehensive    │ **Runtime I**nteg-  │ Hash-Chained Logs,   │
│                 │ Attestation & Zero Trust  │ rity & **N**eutral. │ Breakers & Peer Rev. │
└─────────────────┴───────────────────────────┴─────────────────────┴──────────────────────┘
```

---

## Dual-Persona Crosswalk: Building Agents vs. Using Coding Agents

| Pillar | Building Agents *(Runtime Feature)* | Using Coding Agents *(Daily Dev Workflow)* |
| :--- | :--- | :--- |
| **Order** | Bound an ops agent's environment, tools & approval gates | Bound a coding agent's repo, terminal & secret permissions |
| **Discipline** | Gate prompts & tools with CI SAST, DAST & Pre/Post hooks | Treat READMEs, issues & tool outputs read by agents as untrusted |
| **Integrity** | Harden LLM supply chain, sign builds & log every tool call | Verify package names before coding agents install them (slopsquatting) |
| **Neutrality** | Halt runaway loops with circuit breakers & peer-model review | Independently review every AI-authored diff before merge |

---

## 90-Minute Practitioner On-Ramp

If your team is new to O.D.I.N. and wants a fast, hands-on introduction before the 12-hour workshop series, start with **[`learning_path_90min_guide.md`](learning_path_90min_guide.md)**. It sequences 10 modular units (5 × 3m briefings + 5 × 15m labs) linearly through **Order → Discipline → Integrity → Neutrality** with transition cards that keep learners anchored to all four pillars.

---

## Workshop Progression & Learning Tracks

### Workshop 1: Foundations of Secure Agentic Pipelines (SPVS Level 1)
* **Theme:** Establishing **Order** through Intent and Enforcing Baseline **Discipline**.
* **Core Outcomes:** Students decompose agent architecture into 6 core components, map the Lethal Trifecta (Sensitive Data + Untrusted Input + Unvalidated Actions), enforce the Rule of Two, treat external text/docs as untrusted input, and build automated CI/CD SAST scanners for agent prompts, tool schemas, and secrets.
* **SPVS Alignment:** V1 (Secret Management), V2 (Source Code Verification), V3 (Static Pipeline Controls).
* **Reference Document:** [workshop_1_level_1_order_discipline.md](workshop_1_level_1_order_discipline.md)

### Workshop 2: Automated Hardening, DAST & Cryptographic Provenance (SPVS Level 2)
* **Theme:** Active Defensive **Discipline** and **Build & Supply-Chain Integrity**.
* **Core Outcomes:** Students deploy deterministic Pre/Post execution hooks, automate DAST/adversarial jailbreak fuzzing against agent endpoints, verify package integrity and hermetic isolated runner environments with ephemeral JIT token delegation, and generate cryptographically signed build provenance (SLSA Level 3 with Sigstore/Cosign).
* **SPVS Alignment:** V4 (Hermetic Build Environment), V5 (Dynamic Pipeline Verification / DAST), V6 (Artifact Provenance & Integrity).
* **Reference Document:** [workshop_2_level_2_discipline_integrity.md](workshop_2_level_2_discipline_integrity.md)

### Workshop 3: Comprehensive Attestation, Multi-Model Peer Review & Runtime Governance (SPVS Level 3)
* **Theme:** **Runtime Execution Integrity** (tamper-proof logs) and Objective **Neutrality** (independent halts & review).
* **Core Outcomes:** Students deploy append-only hash-chained execution telemetry (`AuditLogger`), then act independently on that telemetry and proposed actions via real-time behavioral circuit breakers (`CircuitBreakerManager`: loop detection, token runaway, bulk mutation guards, HITL escalation) and an automated multi-model peer review harness (`PeerReviewEvaluator`) so an agent never grades its own homework.
* **SPVS Alignment:** V7 (Tamper-Proof Audit Logging & Attestation), V8 (Continuous Drift & Anomaly Verification), V9 (Independent Dual-Custody & Neutral Verification).
* **Reference Document:** [workshop_3_level_3_integrity_neutrality.md](workshop_3_level_3_integrity_neutrality.md)

---

## Capstone Deliverable: Linear O → D → I → N Walkthrough & Runnable Prototype

Accompanying the workshops is a linear **O → D → I → N** student walkthrough and runnable reference suite:
* **Walkthrough Guide:** [student_walkthrough_ssdlc_guide.md](student_walkthrough_ssdlc_guide.md)
* **90-Min On-Ramp Guide:** [learning_path_90min_guide.md](learning_path_90min_guide.md)
* **Code & CI/CD Assets (repo root):**
  - [`agent_runtime.py`](agent_runtime.py) — Reference agent core with Pre/Post hooks (`Discipline`), hash-chained `AuditLogger` (`Integrity`), and `CircuitBreakerManager` (`Neutrality`).
  - [`sast_pipeline_scanner.py`](sast_pipeline_scanner.py) — AST SAST scanner for secrets, tool definitions, and prompt boundaries.
  - [`vulnerable_agent_example.py`](vulnerable_agent_example.py) — Intentionally vulnerable baseline for Workshop 1.
  - [`dast_redteam_runner.py`](dast_redteam_runner.py) — Dynamic prompt injection, egress SSRF, SQL mutation, loop, and mass-mutation test suite.
  - [`peer_review_evaluator.py`](peer_review_evaluator.py) — Independent multi-model peer review evaluator for unbiased viability scoring.
  - [`pipeline_spvs.yml`](pipeline_spvs.yml) — GitHub Actions workflow demonstrating SPVS Level 1, 2, and 3 gating.

**Powered by [OWASP SPVS](https://github.com/OWASP/www-project-spvs) by Cameron Walters and the great folks at [OWASP Las Vegas](https://owasp.org/www-chapter-las-vegas/).**

<p align="center">
  <a href="https://github.com/mattreya/ODIN"><img src="raiolabsllc.png" alt="Raiolabs LLC" height="90" /></a>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://github.com/OWASP/www-project-spvs"><img src="owasp_spvs_logo.png" alt="OWASP SPVS" height="90" /></a>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://owasp.org/www-chapter-las-vegas/"><img src="owasp_las_vegas_logo.jpeg" alt="OWASP Las Vegas Chapter" height="90" /></a>
</p>
