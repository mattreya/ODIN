# O.D.I.N. & OWASP SPVS Workshop Series: Curriculum Overview

## Course Architecture: Securing Agentic AI Applications Across the SSDLC

**Author & Course Architect:** Matt Raio  
**Framework:** O.D.I.N. (Order, Discipline, Integrity, Neutrality)  
**Standard:** OWASP Secure Pipeline Verification Standard (SPVS) v1.0  
**Target Audience:** DevSecOps Engineers, AI/MLOps Architects, Security Engineers, Graduate Students (SEC460)

---

## Executive Curriculum Summary

As artificial intelligence shifts from passive text generation to autonomous, goal-oriented agents capable of recursive reasoning, tool execution, and environment mutation, traditional application security models fail. Securing agentic systems requires uniting architectural governance with deterministic pipeline verification.

This workshop curriculum implements the **O.D.I.N. Framework** aligned directly with the three assurance levels of the **OWASP Secure Pipeline Verification Standard (SPVS)**:

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│                            THE O.D.I.N. WORKSHOP MATRIX                          │
├─────────────────┬─────────────────────────┬───────────────────┬──────────────────┤
│ Workshop        │ OWASP SPVS Assurance    │ O.D.I.N. Pillar   │ Core Domain      │
├─────────────────┼─────────────────────────┼───────────────────┼──────────────────┤
│ **Workshop 1**  │ Level 1: Basic Pipeline │ **O**rder &       │ SSDLC Intent,    │
│                 │ Security Hygiene        │ **D**iscipline    │ Threat Modeling, │
│                 │                         │                   │ SAST & Secrets   │
├─────────────────┼─────────────────────────┼───────────────────┼──────────────────┤
│ **Workshop 2**  │ Level 2: Advanced       │ **D**iscipline &  │ DAST Red Team,   │
│                 │ Pipeline Hardening      │ **I**ntegrity     │ SLSA Provenance, │
│                 │                         │                   │ Hooks & Gateways │
├─────────────────┼─────────────────────────┼───────────────────┼──────────────────┤
│ **Workshop 3**  │ Level 3: Comprehensive  │ **I**ntegrity &   │ Circuit Breakers,│
│                 │ Attestation & Runtime   │ **N**eutrality    │ Multi-Model Peer │
│                 │ Zero Trust              │                   │ Review, Auditing │
└─────────────────┴─────────────────────────┴───────────────────┴──────────────────┘
```

---

## Workshop Progression & Learning Tracks

### Workshop 1: Foundations of Secure Agentic Pipelines (SPVS Level 1)
* **Theme:** Establishing Order through Intent and Enforcing Baseline Discipline.
* **Core Outcomes:** Students decompose agent architecture into 6 core components, map the Lethal Trifecta (Sensitive Data + Untrusted Input + Unvalidated Actions), enforce the Rule of Two, and build automated CI/CD SAST scanners for agent prompts, tool schemas, and secrets.
* **SPVS Alignment:** V1 (Secret Management), V2 (Source Code Verification), V3 (Static Pipeline Controls).
* **Reference Document:** [workshop_1_level_1_order_discipline.md](file:///home/matt/Documents/Belleview_DevSecOps/DevSecOps_Course/ODIN/workshop_1_level_1_order_discipline.md)

### Workshop 2: Automated Hardening, DAST & Cryptographic Provenance (SPVS Level 2)
* **Theme:** Active Defensive Discipline and Cryptographic Build Integrity.
* **Core Outcomes:** Students implement hermetic, isolated runner environments with ephemeral JIT token delegation, automate DAST/adversarial jailbreak fuzzing against agent endpoints, deploy deterministic Pre/Post execution hooks, and generate cryptographically signed build provenance (SLSA Level 3 with Sigstore/Cosign).
* **SPVS Alignment:** V4 (Hermetic Build Environment), V5 (Dynamic Pipeline Verification / DAST), V6 (Artifact Provenance & Integrity).
* **Reference Document:** [workshop_2_level_2_discipline_integrity.md](file:///home/matt/Documents/Belleview_DevSecOps/DevSecOps_Course/ODIN/workshop_2_level_2_discipline_integrity.md)

### Workshop 3: Comprehensive Attestation, Multi-Model Peer Review & Runtime Governance (SPVS Level 3)
* **Theme:** Immutable Integrity and Objective Operational Neutrality.
* **Core Outcomes:** Students deploy tamper-proof execution telemetry and cryptographic receipts, configure real-time behavioral circuit breakers (loop detection, token runaway, bulk mutation guards, HITL escalation), and construct an automated multi-model peer review harness where independent AI models benchmark and audit prototype safety and viability without operational bias.
* **SPVS Alignment:** V7 (Tamper-Proof Audit Logging & Attestation), V8 (Continuous Drift & Anomaly Verification), V9 (Independent Dual-Custody & Neutral Verification).
* **Reference Document:** [workshop_3_level_3_integrity_neutrality.md](file:///home/matt/Documents/Belleview_DevSecOps/DevSecOps_Course/ODIN/workshop_3_level_3_integrity_neutrality.md)

---

## Capstone Deliverable: The End-to-End Walkthrough & Runnable Prototype

Accompanying the 3 workshops is a complete student walkthrough and production-grade prototype located in:
* **Walkthrough Guide:** [student_walkthrough_ssdlc_guide.md](file:///home/matt/Documents/Belleview_DevSecOps/DevSecOps_Course/ODIN/student_walkthrough_ssdlc_guide.md)
* **Code & CI/CD Assets:**
  - `agent_runtime.py` - Complete agentic core with Pre/Post hooks, identity delegation, and circuit breakers.
  - `sast_pipeline_scanner.py` - SAST scanner for prompt templates and tool definitions.
  - `dast_redteam_runner.py` - Dynamic prompt injection and tool misuse testing suite.
  - `peer_review_evaluator.py` - Multi-model neutrality testing harness for empirical viability testing.
  - `pipeline_spvs.yml` - Production-ready GitHub Actions workflow demonstrating SPVS Level 1, 2, and 3 gating.
