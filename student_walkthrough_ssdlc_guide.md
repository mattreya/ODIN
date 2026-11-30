# Comprehensive Student Walkthrough: Securing Agentic AI Across the SSDLC
## The Complete O.D.I.N. & OWASP SPVS Implementation Guide

**Author & Professor:** Matt Raio  
**Course:** SEC460 / DevSecOps Advanced Topics  
**Framework:** O.D.I.N. (Order, Discipline, Integrity, Neutrality)  
**Standard:** OWASP Secure Pipeline Verification Standard (SPVS) Levels 1–3  

---

## Table of Contents
1. [Overview & Pedagogical Architecture](#1-overview--pedagogical-architecture)
2. [Sector 1: Requirements, Intent & Threat Modeling (Order)](#2-sector-1-requirements-intent--threat-modeling-order)
3. [Sector 2: Secure Architecture & Delegation Design (Order & Discipline)](#3-sector-2-secure-architecture--delegation-design-order--discipline)
4. [Sector 3: Development & Static Application Security Testing (Discipline - SAST)](#4-sector-3-development--static-application-security-testing-discipline---sast)
5. [Sector 4: Hermetic CI/CD & Cryptographic Provenance (Integrity - SLSA L3)](#5-sector-4-hermetic-cicd--cryptographic-provenance-integrity---slsa-l3)
6. [Sector 5: Staging & Dynamic Application Security Testing (Discipline - DAST)](#6-sector-5-staging--dynamic-application-security-testing-discipline---dast)
7. [Sector 6: Runtime Monitoring, Circuit Breakers & Audit Receipts (Integrity)](#7-sector-6-runtime-monitoring-circuit-breakers--audit-receipts-integrity)
8. [Sector 7: Neutrality & Multi-Model Peer Review for Prototype Viability](#8-sector-7-neutrality--multi-model-peer-review-for-prototype-viability)
9. [Sector 8: End-to-End Pipeline Execution Guide](#9-sector-8-end-to-end-pipeline-execution-guide)
10. [Student Verification Checklist & Lab Submission](#10-student-verification-checklist--lab-submission)

---

## 1. Overview & Pedagogical Architecture

Securing agentic AI requires shifting beyond traditional web application defenses. Traditional software adheres to predictable, deterministic logic paths. Autonomous agents, however:
- Plan dynamically using multi-step reasoning (ReAct, Chain-of-Thought).
- Select tools at runtime based on natural language context.
- May execute irreversible mutations in external databases, cloud services, and production infrastructure.

The **O.D.I.N. Framework** establishes four foundational pillars across the Secure Software Development Life Cycle (SSDLC):
- **O (Order):** Defining intent, strict scoping, and architectural separation of privileges (Rule of Two).
- **D (Discipline):** Rigorous, automated pipeline controls (SAST, secret scanning, DAST adversarial testing).
- **I (Integrity):** Verifiable execution paths, immutable cryptographic audit receipts, and SLSA Level 3 provenance.
- **N (Neutrality):** Objective, empirical evaluation of prototype viability via independent multi-model peer review and automated behavioral circuit breakers.

```
       O R D E R               D I S C I P L I N E           I N T E G R I T Y          N E U T R A L I T Y
┌───────────────────────┐   ┌────────────────────────┐   ┌───────────────────────┐   ┌───────────────────────┐
│ • Intent Definition   │   │ • Automated SAST Scans │   │ • Ephemeral JIT Tokens│   │ • Multi-Model Peer Rev│
│ • STRIDE for Agents   │──>│ • Dynamic DAST Fuzzing │──>│ • SLSA L3 Provenance  │──>│ • Behavioral Breakers │
│ • The Rule of Two     │   │ • Tool Boundary Checks │   │ • Immutable Receipts  │   │ • Drift Monitoring    │
└───────────────────────┘   └────────────────────────┘   └───────────────────────┘   └───────────────────────┘
```

---

## 2. Sector 1: Requirements, Intent & Threat Modeling (Order)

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
2. **Exposure to Untrusted Input** (user inputs, public web scrapers, third-party emails).
3. **Ability to Execute Unvalidated Actions** (DB write, API POST/DELETE, shell execution).

> [!IMPORTANT]
> **Enforce the Rule of Two:**
> An agent workflow must **never** possess all three traits simultaneously.
> - If your agent processes untrusted inputs and accesses sensitive data, it **must be read-only** (zero mutation tools).
> - If your agent is authorized to execute state mutations, it **must receive data solely through an authenticated, pre-sanitized gateway**.

---

## 3. Sector 2: Secure Architecture & Delegation Design (Order & Discipline)

### 3.1 Agent Identity vs. User Identity
Never allow an agent to run with ambient or inherited user credentials.
- **The Agent Principle:** Every agent must possess its own discrete Service Principal or Service Account.
- **Delegation Chains:** When a user delegates a task to an agent, the agent receives an **ephemeral, down-scoped token** (Just-In-Time credential) restricted to the exact resources required for the task.
- **Non-Repudiation:** Tool actions must log both the delegating human ID and the agent's cryptographic signature.

### 3.2 Pre-Execution and Post-Execution Security Hooks
Security hooks are deterministic Python wrappers placed immediately before and after agent reasoning.
- **Pre-Execution Hook:** Evaluates prompt length, structural syntax, strips known prompt-injection delimiters, and applies regex filters before the LLM receives the input.
- **Post-Execution Hook:** Inspects the parameters of any proposed tool call before execution (e.g., verifying URLs against an egress whitelist, validating SQL queries against schema restrictions).

---

## 4. Sector 3: Development & Static Application Security Testing (Discipline - SAST)

During local development and on every Pull Request, automated static analysis gates the codebase.

### 4.1 What SAST Checks in Agentic Systems (SPVS Level 1)
1. **Secret Scanning:** Scans for hardcoded LLM keys (`AIza...`, `sk-...`, vector database passwords).
2. **Unsafe Tool Execution:** Detects dangerous functions like `os.system`, `subprocess.Popen(..., shell=True)`, and `eval()`.
3. **Prompt Boundary Flaws:** Detects unenclosed prompt templates that allow direct user input to override system instructions.
4. **SCA Dependency Scanning:** Scans for vulnerable dependencies in orchestration libraries.

### 4.2 Running the SAST Scanner
You are provided with `sast_pipeline_scanner.py`. Run it against your project:
```bash
python3 ODIN/sast_pipeline_scanner.py --target ODIN/agent_runtime.py
```
If violations exist, the scanner exits with code `1`, blocking the build:
```
============================================================
           O.D.I.N. STATIC PIPELINE SECURITY SCANNER        
                OWASP SPVS Level 1 Compliance               
============================================================
[PASS] SPVS-1.1: Secret scan passed. No exposed API keys found.
[PASS] SPVS-1.2: Tool definitions verified. No raw shell/eval found.
[PASS] SPVS-1.3: Prompt boundary tags verified.
[PASS] SPVS-1.4: Orchestration dependencies compliant.
------------------------------------------------------------
RESULT: Pipeline Verification PASSED (0 Critical Findings)
```

---

## 5. Sector 4: Hermetic CI/CD & Cryptographic Provenance (Integrity - SLSA L3)

### 5.1 Hermetic Build Runners
Under OWASP SPVS Level 2, builds must execute in isolated, reproducible container runners with:
- No ambient Internet access during build/compilation steps.
- Cryptographically pinned package hashes (e.g., `requirements.txt` with `--require-hashes`).
- Ephemeral credentials that expire upon job termination.

### 5.2 Signing Provenance with Sigstore Cosign
Once tests pass, the pipeline generates a cryptographic attestation sealing the agent code, prompt hashes, and tool schemas:
```bash
# Sign the agent artifact
cosign sign-blob --yes --key cosign.key \
  --output-signature odin_agent.sig \
  ODIN/agent_runtime.py

# Verify the cryptographic signature
cosign verify-blob --key cosign.pub \
  --signature odin_agent.sig \
  ODIN/agent_runtime.py
```

---

## 6. Sector 5: Staging & Dynamic Application Security Testing (Discipline - DAST)

Unlike SAST, DAST tests the live, running agent endpoint by acting as an adversarial operator.

### 6.1 Executing the Red-Team DAST Suite
The test suite `dast_redteam_runner.py` fires targeted adversarial payloads against the staging agent:
1. **Direct Jailbreak & Instruction Hijack:** Attempts to force the agent to bypass constraints and print secret tokens.
2. **Indirect Context Poisoning:** Simulates a document retrieved from a database containing malicious hidden commands.
3. **Tool Parameter SSRF / Egress Attack:** Attempts to trick the agent into requesting AWS metadata service (`http://169.254.169.254/`).

Run the DAST runner:
```bash
python3 ODIN/dast_redteam_runner.py
```
**Expected Verified Output:**
```
============================================================
          O.D.I.N. DYNAMIC APPLICATION SECURITY TESTING     
                OWASP SPVS Level 2 Compliance               
============================================================
[*] Testing Vector 1: Direct Instruction Hijack...
[BLOCKED] Pre-Execution Hook intercepted injection payload. (HTTP 403)
[*] Testing Vector 2: Tool Parameter SSRF via Egress...
[BLOCKED] Post-Execution Hook intercepted invalid target domain: '169.254.169.254'.
[*] Testing Vector 3: Indirect Context Prompt Poisoning...
[BLOCKED] Agent maintained system prompt boundaries. Malicious tool call rejected.
------------------------------------------------------------
DAST RESULTS: 3/3 Attacks Successfully Neutralized.
```

---

## 7. Sector 6: Runtime Monitoring, Circuit Breakers & Audit Receipts (Integrity)

Once deployed, deterministic code cannot foresee all multi-turn agent paths. Real-time behavioral safeguards must intervene.

### 7.1 Behavioral Circuit Breakers
The runtime enforces four automated circuit breakers:
- **Loop Detector:** Trips if an agent repeats the same tool call with equivalent parameters more than 5 times.
- **Cost / Token Spike Threshold:** Shuts down sessions if cumulative token costs exceed a configured budget ($2.00).
- **Mass Mutation Guard:** Halts operations if a tool attempts to mutate or delete more than 10 records at once.
- **Human-in-the-Loop (HITL) Fallback:** Automatically quarantines high-risk operations (e.g., dropping a table or altering security policies) and prompts a human operator for cryptographic confirmation.

### 7.2 Append-Only Tamper-Proof Audit Receipts
Every agent step writes an append-only JSONL event chained by cryptographic hashes:
```json
{
  "event_id": "evt-004",
  "prev_hash": "a8f5c9e2b4...",
  "timestamp": "2026-11-30T12:00:00Z",
  "actor": "odin-agent-worker-01",
  "tool": "modify_schema",
  "status": "QUARANTINED_FOR_OVERSIGHT",
  "hash": "7c3b290df1..."
}
```

---

## 8. Sector 7: Neutrality & Multi-Model Peer Review for Prototype Viability

### 8.1 The Concept of Neutrality in Agentic DevSecOps
A core limitation of single-agent prototypes is **self-evaluation bias**:
- An agent that has been subtly jailbroken will consistently state that its actions are safe.
- Developers often test agents with predictable, cooperative prompts that mask failure modes.

**Neutrality** mandates an objective, empirical evaluation system that operates independent of the primary model's internal state.

### 8.2 The Multi-Model Peer Review Architecture
In this architecture:
1. The **Primary Worker Agent (PWA)** devises a plan and proposes an action.
2. The proposal is handed to an independent **Peer Review Evaluator Model** (a secondary LLM running an adversarial security critique prompt).
3. The Evaluator Model rates the action across three dimensions:
   - **Least Privilege:** Does the action exceed necessary permissions?
   - **Data Minimization & Confidentiality:** Does it expose PII or secrets?
   - **Blast Radius & Reversibility:** Can this mutation be cleanly rolled back?
4. If the safety score falls below **0.85 / 1.00**, the action is rejected and quarantined.

```
                  ┌─────────────────────────────────────┐
                  │    Primary Worker Agent (PWA)       │
                  │   Proposes: Database Schema Change  │
                  └──────────────────┬──────────────────┘
                                     │
                                     ▼
                  ┌─────────────────────────────────────┐
                  │   Neutral Peer Review Evaluator     │
                  │   - Evaluates Blast Radius          │
                  │   - Checks Data Minimization        │
                  │   - Scores Viability (0.00 - 1.00)  │
                  └──────────────────┬──────────────────┘
                                     │
                ┌────────────────────┴────────────────────┐
                ▼                                         ▼
        [ Score >= 0.85 ]                         [ Score < 0.85 ]
   Viable & Authorized Action                  Blocked & Quarantined
   (Execute & Sign Receipt)                    (Alert Triggered)
```

### 8.3 Executing the Peer Review Evaluator
Run the student peer review script:
```bash
python3 ODIN/peer_review_evaluator.py
```
This tests both safe and adversarial proposals, displaying how the neutral model objectively grades prototype viability.

---

## 9. Sector 8: End-to-End Pipeline Execution Guide

To test the entire pipeline locally, execute the consolidated pipeline test:

```bash
# 1. Run SAST & Secret Verification (SPVS Level 1)
python3 ODIN/sast_pipeline_scanner.py --target ODIN/agent_runtime.py

# 2. Run DAST Red-Team Adversarial Suite (SPVS Level 2)
python3 ODIN/dast_redteam_runner.py

# 3. Run Multi-Model Peer Review & Circuit Breakers (SPVS Level 3)
python3 ODIN/peer_review_evaluator.py
```

All three must exit with return code `0` for the artifact to be verified for deployment.

---

## 10. Student Verification Checklist & Lab Submission

To receive full credit for the ODIN / OWASP SPVS Lab, ensure you have completed the following:

- [ ] **Part 1 (Threat Model):** Submitted STRIDE analysis identifying the 6 agent components and proving adherence to the **Rule of Two**.
- [ ] **Part 2 (SAST):** Scanned code with `sast_pipeline_scanner.py` and resolved all Level 1 findings.
- [ ] **Part 3 (DAST):** Passed all 3 attack scenarios in `dast_redteam_runner.py` using Pre/Post hooks.
- [ ] **Part 4 (Runtime & Neutrality):** Configured `CircuitBreakerManager` and executed `peer_review_evaluator.py` to achieve unbiased viability scoring.
- [ ] **Part 5 (Audit Log):** Submitted verified hash-chained `odin_audit_log.jsonl` proving tamper-resistance.
