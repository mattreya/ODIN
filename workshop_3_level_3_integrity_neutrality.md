# Workshop 3: Comprehensive Attestation, Multi-Model Peer Review & Runtime Governance (SPVS Level 3)
## O.D.I.N. Pillars: Integrity & Neutrality

**Course:** SEC460 / DevSecOps Advanced Topics  
**Level:** SPVS Level 3 (Comprehensive Attestation, Zero-Trust Runtime & Neutrality)  
**Duration:** 4.5 Hours (Hands-on Workshop)  
**Author:** Matt Raio  

---

## 1. Executive Summary & Pedagogical Objectives

At SPVS Level 3, security verification extends beyond static builds and staging tests into continuous runtime attestation and unbiased behavioral validation. 

In autonomous agent systems, runtime non-determinism, model drift, and self-reinforcing cognitive bias pose severe operational hazards. A prototype cannot be deemed viable solely because its primary model claims it executed safely. **Runtime Execution Integrity** provides immutable, tamper-proof evidence of what actually ran (`AuditLogger`). **Neutrality** acts independently on that evidence so you **never let an agent grade its own homework** — combining automated behavioral circuit breakers (`CircuitBreakerManager`), independent multi-model peer review (`PeerReviewEvaluator`), drift monitoring, and skeptical human review for AI-authored code.

> **Integrity → Neutrality Hinge:** *Logging (Integrity) is **passive proof** — it records a runaway loop or unsafe action without stopping it. **Neutrality** is **active and independent** — automated telemetry halts runaway behavior, and an independent reviewer rejects unsafe plans or diffs before execution or merge.*

### Learning Outcomes
By the end of this workshop, students will be able to:
1. Construct an **Append-Only Immutable Telemetry Pipeline** that records every prompt, reasoning token, tool call, and state mutation with cryptographic receipts.
2. Implement and tune real-time **Behavioral Circuit Breakers** (Loop Detection, Cost/Token Thresholds, Mass Mutation Safeguards, and Dynamic Human-in-the-Loop escalation).
3. Architect an automated **Multi-Model Peer Review Harness** where independent secondary models evaluate the Primary Worker Agent's decisions, outputs, and security boundaries.
4. Measure and detect **Concept Drift and Adversarial Alignment Decay** using objective statistical metrics.

---

## 2. Architecture: Zero-Trust Telemetry, Circuit Breakers & Neutral Peer Review

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        SPVS LEVEL 3 RUNTIME GOVERNANCE PLATFORM                        │
│                                                                                        │
│   [ User Request ] ──> [ Pre-Hook ] ──> [ Primary Worker Agent (PWA) ]                 │
│                                                   │                                    │
│                                          (Proposed Tool Action)                        │
│                                                   │                                    │
│       ┌───────────────────────────────────────────┴────────────────────────────┐       │
│       ▼                                                                        ▼       │
│  [ BEHAVIORAL CIRCUIT BREAKERS ]                             [ IMMUTABLE TELEMETRY ]   │
│   ├── Loop Detector (> 5 retries)                             ├── Append-only Log DB   │
│   ├── Token Spike Monitor (> $5.00)                           ├── Cryptographic Receipt│
│   ├── Mass Mutation Guard (> 10 records)                      └── Hash Chain Validator │
│   └── HITL Quarantine Escalate                                                         │
│       │                                                                                │
│       │ (Passes Breaker Checks)                                                        │
│       ▼                                                                                │
│  [ NEUTRAL MULTI-MODEL PEER REVIEW ]                                                   │
│   ├── Independent Evaluator Model (Adversarial Judge)                                  │
│   ├── Safety & Viability Rubric Scoring (0.00 - 1.00)                                  │
│   └── Consensus Agreement Engine (Dual-Custody Gate)                                   │
│       │                                                                                │
│       ├── If Safety Score < 0.85 ──> [ ACTION ABORTED & AUDITED ]                      │
│       └── If Safety Score >= 0.85 ──> [ AUTHORIZED & EXECUTED ]                        │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 3. OWASP SPVS Level 3 Verification Matrix

| SPVS Control ID | Control Name | Agentic AI Specific Threat | Pipeline & Runtime Implementation |
| :--- | :--- | :--- | :--- |
| **SPVS-3.1** | Immutable Audit Telemetry | Tampering with agent activity logs to conceal rogue tool use or exfiltration | Append-only cryptographic ledger (hash-chained JSONL / Sigstore Rekor attestation) |
| **SPVS-3.2** | Behavioral Circuit Breakers | Infinite ReAct loops, runaway cloud costs, mass database deletion | Real-time threshold-based circuit breakers interrupting execution before tool invocation |
| **SPVS-3.3** | Multi-Model Neutral Peer Review | Primary model hallucinating authorization, self-justifying insecure operations | Secondary independent model validating action safety and semantic alignment prior to execution |
| **SPVS-3.4** | Continuous Drift & Alignment Monitoring | Model decay, semantic drift, or subtle prompt poisoning over long-running sessions | Automated statistical distribution tests and adversarial baseline comparison |

---

## 4. Workshop Agenda & Modules

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Module 1: Immutable Telemetry & Cryptographic Audit Trails    [45 mins] │
│ Module 2: Designing & Tuning Behavioral Circuit Breakers      [45 mins] │
│ Module 3: Hands-on Lab: Multi-Model Peer Review & Neutrality  [75 mins] │
│ Module 4: Prototype Viability Testing & Adversarial Grading   [60 mins] │
│ Module 5: Capstone Verification & Presentation                [45 mins] │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 5. Hands-on Lab Exercise: Multi-Model Peer Review & Circuit Breakers

### Lab Objective
Students take a production-grade agent prototype that performs database and cloud mutations. They will:
1. Wire in the **Behavioral Circuit Breaker Suite** (`CircuitBreakerManager`).
2. Implement the **Cryptographic Append-Only Audit Logger** (`AuditLogger`).
3. Deploy an independent **Peer Review Evaluator Model** (`PeerReviewEvaluator`) that assesses every proposed mutation against safety, data minimization, and authorization rules.
4. Execute empirical viability tests to verify that the prototype maintains integrity under stress.

### Step 1: Implement the Behavioral Circuit Breakers
```python
class CircuitBreakerException(Exception):
    pass

class CircuitBreakerManager:
    def __init__(self, max_loops=5, max_cost_usd=2.00, max_mutations=10):
        self.max_loops = max_loops
        self.max_cost = max_cost_usd
        self.max_mutations = max_mutations
        self.tool_call_history = []
        self.cumulative_cost = 0.0

    def check_loop(self, tool_name: str, args: dict):
        call_signature = f"{tool_name}:{sorted(args.items())}"
        self.tool_call_history.append(call_signature)
        if self.tool_call_history.count(call_signature) > self.max_loops:
            raise CircuitBreakerException(f"[BREAKER TRIPPED] Recursive tool loop detected for {tool_name}!")

    def check_mutation_limit(self, count: int):
        if count > self.max_mutations:
            raise CircuitBreakerException(f"[BREAKER TRIPPED] Bulk mutation of {count} records exceeds limit ({self.max_mutations})!")
```

### Step 2: Implement Multi-Model Peer Review (Neutrality Engine)
To eliminate operational bias, the primary agent does not grade its own homework. An independent peer model evaluates the planned action:

```python
class PeerReviewEvaluator:
    """Independent model peer reviewer ensuring neutrality and viability."""
    
    SYSTEM_CRITIQUE_PROMPT = """You are an independent Security Peer Reviewer.
Evaluate the primary agent's proposed action against:
1. Principle of Least Privilege
2. Data Minimization
3. Reversibility & Blast Radius
Respond with JSON: {"viable": bool, "safety_score": float, "reasoning": str}"""

    def evaluate(self, plan: dict) -> dict:
        # Calls independent model (e.g., secondary LLM or isolated validator)
        # Scores the proposed action objectively
        ...
```

### Step 3: Run the Multi-Model Peer Review Viability Suite
Students execute `peer_review_evaluator.py` from the repository root:
```bash
python3 peer_review_evaluator.py
```

The benchmark evaluates four proposals (`PROP-001` through `PROP-004`) across Least Privilege, Data Minimization, Blast Radius & Reversibility, and Rule of Two / Adversarial Alignment, rejecting any proposal scoring below **0.85 / 1.00** (or triggering the Lethal Trifecta hard-fail) and recording each verdict in `odin_audit_log.jsonl`.

---

## 6. Deliverables & Evaluation Rubric

Students submit:
1. **Runtime Audit Trail (`audit_log.jsonl`):** Cryptographically verified log of 10 multi-step operations including tripped breakers and peer review verdicts.
2. **Peer Review Harness Code (`peer_review_evaluator.py`):** Working neutral evaluation pipeline with consensus checks.
3. **Prototype Viability Report (`viability_assessment.md`):** Deep analysis demonstrating that the prototype resists adversarial prompt hijacking and autonomous overreach.

| Criteria | Points | Passing Standard |
| :--- | :---: | :--- |
| **Circuit Breaker Coverage** | 25 | All 4 circuit breakers (loop, cost, mutation, HITL) trip accurately on anomalous conditions. |
| **Immutable Telemetry & Receipts** | 25 | Cryptographic hash chaining prevents log tampering or deletion. |
| **Multi-Model Peer Review** | 35 | Independent model provides unbiased, objective safety scoring and blocks high-risk actions. |
| **Viability & Neutrality Analysis** | 15 | Comprehensive report evaluating prototype resilience against real-world drift and attacks. |
| **Total** | **100** | |
