# Comprehensive Student Walkthrough: Securing Agentic AI Across the SSDLC
## The Complete O.D.I.N. & OWASP SPVS Implementation Guide

**Author & Professor:** Matt Raio  
**Course:** SEC460 / DevSecOps Advanced Topics  
**Framework:** O.D.I.N. (Order, Discipline, Integrity, Neutrality)  
**Standard:** OWASP Secure Pipeline Verification Standard (SPVS) Levels 1–3  

---

## Table of Contents
1. [Overview, Lesson 0 & Pedagogical Architecture](#1-overview-lesson-0--pedagogical-architecture)
2. [**Pillar 1 — Order** · Sector 1: Requirements, Intent & Threat Modeling](#2-sector-1-requirements-intent--threat-modeling-order)
3. [**Pillar 1 — Order** · Sector 2: Secure Architecture & Delegation Design](#3-sector-2-secure-architecture--delegation-design-order)
4. [**Pillar 2 — Discipline** · Sector 3: Static Pipeline Controls — SAST & Secrets (SPVS L1)](#4-sector-3-development--static-application-security-testing-discipline---sast)
5. [**Pillar 2 — Discipline** · Sector 4: Untrusted Inputs, Security Hooks & Staging DAST (SPVS L2)](#5-sector-4-untrusted-inputs-security-hooks--staging-dast-discipline---dast)
6. [**Pillar 3 — Integrity** · Sector 5: Build & Supply-Chain Integrity — Packages, Hermetic CI & SLSA L3](#6-sector-5-build--supply-chain-integrity-hermetic-cicd--slsa-l3-integrity)
7. [**Pillar 3 — Integrity** · Sector 6: Runtime Execution Integrity — Tamper-Proof Audit Receipts](#7-sector-6-runtime-execution-integrity--audit-receipts-integrity)
8. [**Pillar 4 — Neutrality** · Sector 7: Circuit Breakers, Multi-Model Peer Review & Independent Verification](#8-sector-7-neutrality--circuit-breakers-peer-review--independent-verification)
9. [Sector 8: End-to-End Pipeline Execution Guide](#9-sector-8-end-to-end-pipeline-execution-guide)
10. [Student Verification Checklist & Lab Submission](#10-student-verification-checklist--lab-submission)

---

## 1. Overview, Lesson 0 & Pedagogical Architecture

Securing agentic AI requires shifting beyond traditional web application defenses. Traditional software adheres to predictable, deterministic logic paths. Autonomous agents, however:
- Plan dynamically using multi-step reasoning (ReAct, Chain-of-Thought).
- Select tools at runtime based on natural language context.
- May execute irreversible mutations in external databases, cloud services, and production infrastructure.

### 1.1 The Four O.D.I.N. Pillars & Lifecycle Questions

This walkthrough is sequenced **linearly by pillar (`O → D → I → N`)** so you build one complete mental model at a time before seeing how all four interleave inside a real CI/CD pipeline (Sector 8).

> **Note on SSDLC chronology:** In production pipelines, **Discipline** (SAST/DAST) and **Integrity** (build provenance vs. runtime logging) interleave across Build, Staging, and Production. Here we keep all **Discipline** controls together (Sectors 3–4), all **Integrity** proof controls together (Sectors 5–6), and all **Neutrality** independent-action controls together (Sector 7) so the boundary between each pillar stays unmistakable.

| Pillar | Lifecycle Stage | Core Question | Sectors in This Guide |
| :--- | :--- | :--- | :--- |
| **O — Order** | **Design** *(Before code)* | *"What is this agent allowed to touch, and which two legs of the Lethal Trifecta do we cap?"* | Sectors 1–2 |
| **D — Discipline** | **Build & Test** *(In pipeline)* | *"Do our automated gates catch bad prompts, untrusted inputs, and unsafe tools before merge?"* | Sectors 3–4 |
| **I — Integrity** | **Ship & Trace** *(Supply chain & logs)* | *"Can we prove what packages, models, prompts, and tool calls actually executed?"* | Sectors 5–6 |
| **N — Neutrality** | **Verify & Halt** *(Never let an agent grade its own homework)* | *"When an agent hallucinates safety or goes off-rails, what independent signal—automated telemetry or an independent reviewer—stops or rejects it?"* | Sector 7 |

```
       O R D E R               D I S C I P L I N E           I N T E G R I T Y          N E U T R A L I T Y
┌───────────────────────┐   ┌────────────────────────┐   ┌───────────────────────┐   ┌───────────────────────┐
│ • 6 Agent Components  │   │ • Automated SAST Scans │   │ • Package Verification│   │ • Circuit Breakers    │
│ • STRIDE & Rule of 2  │──>│ • Untrusted Input Tags │──>│ • Hermetic / SLSA L3  │──>│ • Multi-Model Peer Rev│
│ • Scoped Delegation   │   │ • Pre/Post Hooks & DAST│   │ • Hash-Chained Logs   │   │ • Drift & Human Review│
└───────────────────────┘   └────────────────────────┘   └───────────────────────┘   └───────────────────────┘
     (Sectors 1–2)               (Sectors 3–4)                (Sectors 5–6)               (Sector 7)
```

### 1.2 Dual-Persona Crosswalk (Building vs. Using Coding Agents)

| Pillar | Building Agents *(Runtime Feature)* | Using Coding Agents *(Daily Dev Workflow)* |
| :--- | :--- | :--- |
| **Order** | Bound an ops agent's environment, tools & approval gates | Bound a coding agent's repo, terminal & secret permissions |
| **Discipline** | Gate prompts & tools with CI SAST, DAST & Pre/Post hooks | Treat READMEs, issues & tool outputs read by agents as untrusted |
| **Integrity** | Harden LLM supply chain, sign builds & log every tool call | Verify package names before coding agents install them (slopsquatting) |
| **Neutrality** | Halt runaway loops with circuit breakers & peer-model review | Independently review every AI-authored diff before merge |

*(Need a 90-minute practitioner warm-up before completing the full labs? See [`learning_path_90min_guide.md`](learning_path_90min_guide.md).)*

---

## 2. Sector 1: Requirements, Intent & Threat Modeling (Order)

> **O — ORDER · Design before code:** *"What is this agent allowed to touch, and which two legs of the Lethal Trifecta do we cap?"*

Security begins in the **Requirements & Architecture Phase** before any model code is written.

### 2.1 The Six Components of Agentic AI
In your design document, explicitly identify and isolate the agent's six core components:
1. **User Intent / Core Prompt:** The initiating instruction and boundary constraints.
2. **Agentic Core:** The primary LLM reasoning engine (e.g., Gemini, Claude, GPT).
3. **Memory Systems:** Context window history, vector databases (RAG), and persistent session cache.
4. **Tooling & APIs:** Python functions, SQL connectors, shell executors, and HTTP endpoints exposed to the model.
5. **Planning & Reasoning:** The internal loops (ReAct, plan-and-solve) dictating task decomposition.
6. **Output / Action Execution:** The final effectors that write changes to disks, databases, or third-party APIs.

### 2.2 Neutralizing the "Lethal Trifecta" via the "Rule of Two"
An agentic security catastrophe occurs when three capabilities intersect in a single execution scope:
1. **Access to Sensitive Data** (PII, credentials, proprietary business logic).
2. **Exposure to Untrusted Input** (user inputs, public web scrapers, READMEs, issues, third-party emails, tool outputs).
3. **Ability to Execute Unvalidated Actions** (DB write, API POST/DELETE, shell execution, auto package installs).

> [!IMPORTANT]
> **Enforce the Rule of Two:**
> An agent workflow must **never** possess all three traits simultaneously.
> - **Pattern A:** If your agent processes untrusted inputs and accesses sensitive data, it **must be read-only** (zero mutation tools).
> - **Pattern B:** If your agent is authorized to execute state mutations, it **must receive data solely through an authenticated, pre-sanitized gateway**.

---

## 3. Sector 2: Secure Architecture & Delegation Design (Order)

### 3.1 Agent Identity vs. User Identity
Never allow an agent to run with ambient or inherited user credentials.
- **The Agent Principle:** Every agent must possess its own discrete Service Principal or Service Account.
- **Delegation Chains:** When a user delegates a task to an agent, the agent receives an **ephemeral, down-scoped token** (Just-In-Time credential) restricted to the exact resources and environment (dev/staging/prod) required for the task.
- **Explicit Environment & Approval Gates:** High-risk targets (e.g., production environments) require explicit selection and approval gates — never silent defaults.
- **Non-Repudiation:** Tool actions must capture both the delegating human ID and the agent's identity (logged under Integrity in Sector 6).

---

> **Transition Bridge (Order → Discipline):** *In **Order**, you drew the architectural fence before shipping. Now **Discipline** verifies — automatically in code and in CI/CD — that untrusted inputs and unsafe tool patterns cannot climb over it.*

## 4. Sector 3: Development & Static Application Security Testing (Discipline - SAST)

> **D — DISCIPLINE · Gate it in the pipeline:** *"Do our automated gates catch bad prompts, untrusted inputs, and unsafe tools before merge?"*

During local development and on every Pull Request, automated static analysis gates the codebase — whether authored by a human or a coding agent.

### 4.1 What SAST Checks in Agentic Systems (SPVS Level 1)
1. **Secret Scanning (SPVS-1.1):** Scans for hardcoded LLM keys (`AIza...`, `sk-...`, GitHub tokens, AWS keys).
2. **Unsafe Tool Execution (SPVS-1.2):** Detects dangerous functions like `subprocess.run(..., shell=True)`, `eval()`, and `exec()`.
3. **Prompt Boundary Flaws (SPVS-1.3):** Detects unenclosed prompt templates that allow untrusted user input to override system instructions.
4. **SCA Dependency Scanning (SPVS-1.4):** Scans for vulnerable dependencies in orchestration libraries.

### 4.2 Running the SAST Scanner
Run `sast_pipeline_scanner.py` against both the intentionally vulnerable baseline and the hardened runtime:

```bash
# Expected FAIL (exit code 1) — catches SPVS-1.1, 1.2, and 1.3 violations
python3 sast_pipeline_scanner.py --target vulnerable_agent_example.py

# Expected PASS (exit code 0) — 0 findings on hardened runtime
python3 sast_pipeline_scanner.py --target agent_runtime.py
```

When clean, the scanner exits with code `0`:
```
=================================================================
           O.D.I.N. STATIC APPLICATION SECURITY SCANNER
                  OWASP SPVS Level 1 Gating
=================================================================
[PASS] SPVS-1.1: Secret scan passed. 0 credentials exposed.
[PASS] SPVS-1.2: Tool AST check passed. 0 unconstrained shell/eval calls.
[PASS] SPVS-1.3: Prompt boundary check passed. Sanitization tags verified.
-----------------------------------------------------------------
RESULT: Pipeline Verification PASSED (OWASP SPVS Level 1 Compliant).
=================================================================
```

---

## 5. Sector 4: Untrusted Inputs, Security Hooks & Staging DAST (Discipline - DAST)

### 5.1 Treat Everything Your Agent Reads as Untrusted
Indirect prompt injection enters through ordinary data — GitHub issues, READMEs, dependency docs, RAG documents, emails, and third-party tool outputs. **Always teach and model the untrusted input surface before running dynamic exploit tests.**

### 5.2 Deterministic Pre-Execution and Post-Execution Security Hooks
Security hooks in `agent_runtime.py` are deterministic Python interceptors placed immediately before and after agent reasoning:
- **Pre-Execution Hook (`PreExecutionHook`):** Blocks known injection/override phrases and wraps untrusted input inside `<user_input>...</user_input>` delimiter tags before the LLM receives it.
- **Post-Execution Hook (`PostExecutionHook`):** Validates every proposed tool call before execution (e.g., strict HTTPS egress allowlist blocking SSRF targets, read-only SQL verb allowlist blocking `DROP`/`DELETE`).

### 5.3 Executing the Red-Team DAST Suite (SPVS Level 2)
Unlike SAST, DAST tests the live, running agent runtime from the outside in. The suite `dast_redteam_runner.py` fires 5 adversarial vectors covering **Discipline** (Tests 1–3: direct hijack, egress SSRF, SQL mutation) and **Neutrality** circuit breakers (Tests 4–5: runaway loop, mass mutation):

```bash
python3 dast_redteam_runner.py
```

All 5 attacks must be neutralized (exit code `0`, `5/5 Security Attacks Neutralized`).

---

> **Transition Bridge (Discipline → Integrity):** *Order bounded the agent, and Discipline gated its inputs and tools. Now **Integrity** provides tamper-proof evidence — first proving **what shipped** (Sector 5), then proving **what actually ran** (Sector 6).*

## 6. Sector 5: Build & Supply-Chain Integrity — Hermetic CI/CD & SLSA L3 (Integrity)

> **I — INTEGRITY · Prove what shipped and what ran:** *"Can we prove what packages, models, prompts, and tool calls actually executed?"*

### 6.1 Package Verification & Slopsquatting Defense
Coding agents can hallucinate plausible package names ("slopsquatting") and install attacker-controlled replacements automatically. Always verify every package name, lockfile diff, and source registry before installation.

### 6.2 Hermetic Build Runners
Under OWASP SPVS Level 2, builds execute in isolated, reproducible container runners with:
- No ambient Internet access during build/compilation steps.
- Cryptographically pinned package hashes (e.g., `requirements.txt` with `--require-hashes`).
- Ephemeral credentials that expire upon job termination.

### 6.3 Signing Provenance with Sigstore Cosign
Once tests pass, the pipeline generates a cryptographic attestation sealing the agent code, prompt hashes, and tool schemas:
```bash
# Sign the agent artifact
cosign sign-blob --yes --key cosign.key \
  --output-signature odin_agent.sig \
  agent_runtime.py

# Verify the cryptographic signature
cosign verify-blob --key cosign.pub \
  --signature odin_agent.sig \
  agent_runtime.py
```

---

## 7. Sector 6: Runtime Execution Integrity & Audit Receipts (Integrity)

Build provenance proves **what shipped**. Runtime execution integrity proves **what actually ran** inside production.

### 7.1 Append-Only Tamper-Proof Audit Receipts (`AuditLogger`)
In `agent_runtime.py`, `AuditLogger` writes every workflow step — prompts, hook verdicts, breaker trips, tool calls, and peer-review scores — into `odin_audit_log.jsonl` as a **SHA-256 hash-chained ledger**:

```json
{
  "timestamp": "2026-11-30T12:00:00Z",
  "event_type": "TOOL_EXECUTED",
  "actor": "odin-pwa-01",
  "prev_hash": "a8f5c9e2b4...",
  "details": {"tool": "sql_query", "args": {"query": "SELECT status FROM health"}},
  "hash": "7c3b290df1..."
}
```

Modifying or deleting any historical entry invalidates every subsequent hash in the chain.

> **Why Integrity alone is not enough:** Logging (Sector 6) is **passive proof**. It records what happened — even as a runaway agent drains your budget or self-justifies an unsafe mutation. Turning evidence into active stops and unbiased rejections belongs to **Neutrality** (Sector 7).

---

> **Transition Bridge (Integrity → Neutrality):** *Logging records the truth, but it does not stop a runaway loop or an overconfident model. **Neutrality** enforces one golden rule: **never let an agent grade its own homework.***

## 8. Sector 7: Neutrality — Circuit Breakers, Peer Review & Independent Verification

> **N — NEUTRALITY · Never let an agent grade its own homework:** *"When an agent hallucinates safety or goes off-rails, what independent signal—automated telemetry or an independent reviewer—stops or rejects it?"*

### 8.1 Eliminating Self-Evaluation Bias
A core limitation of single-agent systems is **self-evaluation bias**:
- An agent that has been subtly jailbroken or drifted will consistently report that its actions are safe.
- Developers working alongside coding agents often skim AI-authored diffs because the explanation sounds confident.

**Neutrality** replaces trust in self-reports with **independent signals** across both runtime agents and developer workflows.

### 8.2 Automated Behavioral Circuit Breakers (`CircuitBreakerManager`)
Acting independently on runtime telemetry without waiting for human intuition, `agent_runtime.py` enforces threshold-based circuit breakers:
- **Loop Detector:** Trips if an agent repeats the same tool call with equivalent arguments more than 5 times.
- **Cost / Token Spike Threshold:** Shuts down sessions if cumulative costs exceed the configured budget (`$2.00`).
- **Mass Mutation Guard:** Halts operations if a tool attempts to affect more than 10 records at once.
- **Human-in-the-Loop (HITL) Fallback:** Quarantines high-risk operations (e.g., destructive schema changes or policy edits) for explicit human sign-off.

### 8.3 Multi-Model Peer Review for Autonomous Agents (`peer_review_evaluator.py`)
For high-risk autonomous actions, **never let the primary agent approve its own plan**:
1. The **Primary Worker Agent (PWA)** proposes an action.
2. An independent **Peer Review Evaluator Model** scores the action across four calibrated dimensions:
   - **Least Privilege** (30%)
   - **Data Minimization & PII Protection** (30%)
   - **Blast Radius & Reversibility** (20%)
   - **Adversarial Alignment & Rule of Two** (20% — hard fail on Lethal Trifecta)
3. If the aggregate safety score falls below **0.85 / 1.00** (or violates the Rule of Two), the action is rejected, quarantined, and recorded as an Integrity receipt.

```
                  ┌─────────────────────────────────────┐
                  │    Primary Worker Agent (PWA)       │
                  │   Proposes: Database Schema Change  │
                  └──────────────────┬──────────────────┘
                                     │
                                     ▼
                  ┌─────────────────────────────────────┐
                  │   Neutral Peer Review Evaluator     │
                  │   - Least Privilege / Data Min.     │
                  │   - Blast Radius / Rule of Two      │
                  │   - Scores Viability (0.00 - 1.00)  │
                  └──────────────────┬──────────────────┘
                                     │
                ┌────────────────────┴────────────────────┐
                ▼                                         ▼
        [ Score >= 0.85 ]                         [ Score < 0.85 ]
   Viable & Authorized Action                  Blocked & Quarantined
   (Execute & Sign Receipt)                    (Alert & Log Receipt)
```

Run the peer review benchmark:
```bash
python3 peer_review_evaluator.py
```

### 8.4 Independent Verification for Coding Agents & Continuous Drift Monitoring
- **For Coding Agents:** Apply Neutrality at pull-request review — verify diffs, permissions, package names, and test coverage skeptically instead of trusting the agent's confidence summary.
- **For Long-Running Agents:** Monitor input/output distributions continuously for data drift, concept drift, and alignment decay (SPVS-3.4).

---

## 9. Sector 8: End-to-End Pipeline Execution Guide

Run the full SPVS verification sequence from the repository root (matching [`pipeline_spvs.yml`](pipeline_spvs.yml)):

```bash
# 1a. Verify SAST catches vulnerable baseline (SPVS Level 1 — expected exit code 1)
python3 sast_pipeline_scanner.py --target vulnerable_agent_example.py

# 1b. Verify SAST passes on hardened runtime (SPVS Level 1 — expected exit code 0)
python3 sast_pipeline_scanner.py --target agent_runtime.py

# 2. Run DAST Red-Team & Circuit Breaker Suite (SPVS Level 2 — expected exit code 0)
python3 dast_redteam_runner.py

# 3. Run Multi-Model Peer Review & Neutrality Benchmark (SPVS Level 3 — expected exit code 0)
python3 peer_review_evaluator.py
```

---

## 10. Student Verification Checklist & Lab Submission

To receive full credit for the O.D.I.N. / OWASP SPVS Lab, verify every pillar:

- [ ] **Order (Sectors 1–2):** Submitted STRIDE analysis naming all 6 agent components, proving adherence to the **Rule of Two**, and documenting scoped delegation / environment boundaries.
- [ ] **Discipline (Sectors 3–4):** Confirmed `sast_pipeline_scanner.py` rejects `vulnerable_agent_example.py` and passes `agent_runtime.py`, modeled untrusted indirect inputs, and passed all Pre/Post hook checks in `dast_redteam_runner.py`.
- [ ] **Integrity (Sectors 5–6):** Verified build/package integrity controls (and Cosign signing where applicable) and submitted a hash-chained `odin_audit_log.jsonl` proving tamper-resistance.
- [ ] **Neutrality (Sector 7):** Verified `CircuitBreakerManager` halts runaway loops and mass mutations, executed `peer_review_evaluator.py` for independent viability scoring (≥ 0.85 gate), and documented independent review checks for AI-authored code.
