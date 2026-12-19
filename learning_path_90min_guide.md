<p align="center"><img src="ODIN.jpeg" alt="O.D.I.N. — Securing Agentic AI" width="100%" /></p>

# O.D.I.N. in Practice: 90-Minute Practitioner Learning Path & Facilitator Guide

**Framework:** O.D.I.N. (Order, Discipline, Integrity, Neutrality)  
**Standard Alignment:** OWASP Secure Pipeline Verification Standard (SPVS) Levels 1–3  
**Powered by [OWASP SPVS](https://github.com/OWASP/www-project-spvs) by Cameron Walters and the great folks at [OWASP Las Vegas](https://owasp.org/www-chapter-las-vegas/).**  
**Format:** 10 modular units — **5 × 3m concept briefings** + **5 × 15m hands-on exploit-and-fix labs** (**83% hands on**)  
**Timing:** **90 min** core content · **~102 min** facilitated single sitting · **44 min + 60 min** two-block split  

This guide organizes securing agentic AI into a clear, four-pillar progression for both **engineers building autonomous agents** and **developers working alongside coding agents**. It serves as the hands-on practitioner on-ramp to the full 12-hour SPVS Levels 1–3 workshop series in [`workshops_overview.md`](workshops_overview.md).

---

## 1. Lesson 0 Framing Sheet *(3-Minute Kickoff)*

Before starting Module 1, anchor learners with one shared mental model they will reuse across all four pillars.

### 1.1 The Six Core Components of Agentic AI
Traditional software follows predictable, deterministic control paths. Autonomous agents plan dynamically, choose tools from natural language, and mutate real environments across six components:

```
┌────────────────────────────────────────────────────────────────────────┐
│                        AGENTIC RUNTIME BOUNDARY                        │
│                                                                        │
│   [ 1. User Intent ] ──> [ 5. Planning & Reasoning (ReAct / CoT) ]     │
│                                   │                                    │
│                                   ▼                                    │
│   [ 3. Memory Stores ] <──> [ 2. Agent Core (LLM Engine) ]             │
│   (Context, Vector DB)            │                                    │
│                                   ▼                                    │
│   [ 4. Tooling & APIs ] ──> [ 6. Output / Action Execution ]           │
│   (SQL, Shell, Webhooks)    (State Changes, Database Writes)           │
└────────────────────────────────────────────────────────────────────────┘
```

### 1.2 The Lethal Trifecta & The Rule of Two
Critical agentic failures occur when **three traits overlap in a single execution scope**:

1. **Access to Sensitive Data** — PII, credentials, proprietary code, internal IP.
2. **Exposure to Untrusted Input** — public web pages, user uploads, READMEs, issues, emails, third-party tool outputs.
3. **Ability to Execute Unvalidated Actions** — DB writes, shell commands, API mutations, automatic package installs.

| Rule of Two Status | Configuration | Outcome |
| :--- | :--- | :--- |
| **FORBIDDEN** *(Lethal Trifecta)* | Sensitive Data **+** Untrusted Input **+** Unvalidated Actions | A single indirect prompt injection can exfiltrate secrets or trigger destructive actions autonomously. |
| **ALLOWED — Pattern A** | Sensitive Data **+** Untrusted Input *(read-only — **no** mutation tools)* | Untrusted data cannot trigger irreversible state changes. |
| **ALLOWED — Pattern B** | Sensitive Data **+** State Mutations *(only pre-sanitized, authenticated input)* | Attackers cannot inject instructions into the reasoning path that writes state. |

### 1.3 The Four O.D.I.N. Lifecycle Questions

Keep this four-row map visible throughout the path:

| Pillar | Lifecycle Stage | Core Question | Repo Concept |
| :--- | :--- | :--- | :--- |
| **O — Order** | **Design** *(Before code)* | *"What is this agent allowed to touch, and which two legs of the Lethal Trifecta do we cap?"* | 6 Components, STRIDE for Agents, Rule of Two |
| **D — Discipline** | **Build & Test** *(In pipeline)* | *"Do our automated gates catch bad prompts, untrusted inputs, and unsafe tools before merge?"* | SAST, DAST, Pre/Post Security Hooks |
| **I — Integrity** | **Ship & Trace** *(Supply chain & logs)* | *"Can we prove what packages, models, prompts, and tool calls actually executed?"* | SPVS supply-chain hardening, SLSA L3, hash-chained logs |
| **N — Neutrality** | **Verify & Halt** *(Never let an agent grade its own homework)* | *"When an agent hallucinates safety or goes off-rails, what independent signal—automated telemetry or an independent reviewer—stops or rejects it?"* | Behavioral circuit breakers, multi-model peer review, drift monitoring & independent human review |

---

## 2. 10-Module Curriculum & Dual-Persona Crosswalk

Every module maps cleanly to both personas — **Building Agents (Runtime)** and **Using Coding Agents (Dev Workflow)** — because both share the same four failure modes.

### Part 1 — Prevent & Gate: Order & Discipline *(39 min core)*

| # | Pillar | Module Title | Format & Min | Building Agents *(Runtime Feature)* | Using Coding Agents *(Daily Dev Workflow)* |
| :-: | :--- | :--- | :--- | :--- | :--- |
| **1** | **O** | Trust Boundaries & Agent Threat Modeling | Concept · 3m | STRIDE-style trust-boundary map over tool & memory flow | Map what repos, secrets, and terminals a coding agent can reach |
| **2** | **O** | Enforcing Environment & Approval Boundaries | **Hands-On Lab · 15m** | Stop an ops agent from silently targeting prod; add approval gates | Prevent coding agents from executing commands with prod credentials |
| **3** | **D** | Security Testing in Agentic CI/CD Pipelines | Concept · 3m | Place SAST/DAST gates on prompt templates, tool schemas & code | Ensure AI-generated PRs pass the same automated CI gates as human PRs |
| **4** | **D** | Untrusted Inputs & Indirect Prompt Injection | Concept · 3m | Treat RAG docs & tool outputs as adversarial data | Treat external READMEs, issues & dependency docs read by agents as untrusted |
| **5** | **D** | Exploiting & Mitigating Prompt Injection | **Hands-On Lab · 15m** | Exploit & mitigate direct/indirect prompt injection in staging | Recognize how injected instructions hijack tool calls inside an IDE agent |

*Part 1 closes on a hands-on Exploit & Fix win after teaching indirect injection (M4) ahead of the injection lab (M5).*

### Part 2 — Prove & Independently Halt: Integrity & Neutrality *(51 min core)*

| # | Pillar | Module Title | Format & Min | Building Agents *(Runtime Feature)* | Using Coding Agents *(Daily Dev Workflow)* |
| :-: | :--- | :--- | :--- | :--- | :--- |
| **6** | **I** *(Build)* | Package Verification & Slopsquatting Defense | Concept · 3m | Lock down dependency resolution in agent build images | Catch hallucinated ("slopsquatted") packages before an agent auto-installs them |
| **7** | **I** *(Build)* | Hardening the LLM & Agent Supply Chain | **Hands-On Lab · 15m** | Harden downstream LLM components per SPVS thinking | Verify provenance of third-party plugins, models, and agent skills |
| — | *Reset* | *Build → Runtime Integrity Micro-Break* | *Bridge · 2m* | *Reset between labs: shift from "prove what shipped" to "prove what ran"* | *Connect supply-chain checks to ongoing session observability* |
| **8** | **I** *(Runtime)* | Execution Logging & Audit Telemetry (CWE-778) | **Hands-On Lab · 15m** | Capture prompt, response & tool-call telemetry (CWE-778) | Maintain an audit trail of AI-assisted changes and automated tool actions |
| — | *Bridge* | *Integrity → Neutrality Intro* | *Bridge · 2m* | *Introduce Neutrality before Lab 9: turn passive logs into active halts* | *Frame independent verification: "never let an agent grade its own homework"* |
| **9** | **N** | Circuit Breakers for Runaway Consumption & Loops | **Hands-On Lab · 15m** | Enforce threshold-based circuit breakers on runaway loops/tokens | Put cost, step, and loop caps on autonomous coding sessions |
| **10** | **N** | Independent Verification of AI-Authored Code | Concept · 3m | Forward link to **Multi-Model Peer Review & drift monitoring** (Workshop 3) | Independently verify AI diffs at 4 critical gates instead of trusting confidence |

**Core Totals:** 5 concept briefings (15m) + 5 Hands-On Labs (75m) = **90 min core (83% hands on)** · Part 1 = 39m · Part 2 = 51m.

---

## 3. Verbatim Pillar Transition Cards *(60–90 sec each)*

Read these live between modules or paste them as section intros in any LMS or cohort workspace.

### Card 1 — Before Module 1 *(Entering Order)*
> **O — ORDER · Design before code**  
> *Lifecycle question: "What is this agent allowed to touch, and which two legs of the Lethal Trifecta do we cap?"*
>
> In **Modules 1 and 2**, focus on bounding autonomy architecturally before anything ships. Start by mapping trust boundaries on a single feature's data flow (M1). Then in Lab 2, exploit an ops agent that silently targets production — and fix it with explicit environment selection and approval gates.

### Card 2 — Between Module 2 and Module 3 *(Order → Discipline)*
> **D — DISCIPLINE · Gate it in the pipeline**  
> *Lifecycle question: "Do our automated gates catch bad prompts, untrusted inputs, and unsafe tools before merge?"*
>
> In **Order**, you drew the fence before shipping. Now **Discipline** tests whether untrusted input can climb over it. Start with where automated checks belong in your pipeline (M3), see how indirect injection sneaks in through ordinary text your agent reads (M4), and finish Part 1 by exploiting and fixing prompt injection yourself (M5).

### Card 3 — Between Module 4 and Module 5 *(Untrusted Input → Prompt Injection Lab)*
> **Connecting the dots (Building ↔ Using Coding Agents)**  
> The READMEs, issues, and dependency docs from Module 4 are **untrusted input** — the second leg of the Lethal Trifecta. In **Lab 5**, step into the attacker's shoes, exploit prompt injection against a live sandbox, and implement defenses. This closes Part 1 on a hands-on fix.

### Card 4 — Start of Part 2 / Before Module 6 *(Entering Integrity)*
> **I — INTEGRITY · Prove what shipped and what ran**  
> *Lifecycle question: "Can we prove what packages, models, prompts, and tool calls actually executed?"*
>
> In Part 1, you bounded the agent (**Order**) and tested its gates (**Discipline**). Now you verify **evidence**. Integrity has two halves:
> 1. **Build & Supply-Chain Integrity** (M6–M7): keep spoofed or compromised components out of your stack.
> 2. **Runtime Execution Integrity** (M8): prove every action the agent actually took.

### Card 5 — Between Module 7 and Module 8 *(Micro-Break: Build → Runtime Integrity)*
> **2-Minute Stretch & Shift · Build → Runtime Integrity**  
> Take a quick reset before the next lab.
> - You just verified **what shipped** (packages and downstream LLM components in M6–M7).
> - Next, in **Lab 8**, you verify **what actually ran**. Without execution telemetry, you have no audit trail, no incident timeline, and **no signal for Neutrality to act on** in the next pillar.

### Card 6 — Between Module 8 and Module 9 *(Integrity → Neutrality)*
> **N — NEUTRALITY · Never let an agent grade its own homework**  
> *Lifecycle question: "When an agent hallucinates safety or goes off-rails, what independent signal stops or rejects it?"*
>
> Notice the shift from **Integrity** to **Neutrality**:
> - **Logging (Lab 8) is passive.** It records what happened — even as a runaway agent drains your budget or loops forever.
> - **Neutrality is active and independent.** A jailbroken or overconfident agent will gladly report *"everything looks safe."* So you never let it grade its own homework.
>
> In **Lab 9**, wire **automated telemetry** to halt unbounded consumption without waiting for human intuition. In **Module 10**, apply the exact same principle to coding agents: **independent skeptical review** before merging AI-written code.

### Card 7 — After Module 10 *(Closing Neutrality + Go Deeper)*
> **Wrap-Up · All Four Pillars Connected**  
> Module 10 covered the human-in-the-loop side of Neutrality for coding agents. When you move from **coding agents you supervise** to **autonomous agents running 24/7**, independent verification scales through **Multi-Model Peer Review** and **continuous drift monitoring** — pairing a Primary Worker Agent with an independent Evaluator Model that scores least privilege, data minimization, and blast radius before high-risk actions execute.
>
> Run the reference scripts in this repository (`sast_pipeline_scanner.py`, `dast_redteam_runner.py`, `agent_runtime.py`, and `peer_review_evaluator.py`) to build all four pillars end-to-end.

---

## 4. Facilitator Run-of-Show

### Option A — Single Sitting *(102 min total: 90m core + 12m framing/breaks/transitions)*

| Clock | Duration | Activity | Pillar / Note |
| :--- | :---: | :--- | :--- |
| `00:00–00:03` | 3m | **Lesson 0 Kickoff** (6 Components, Lethal Trifecta, 4 Questions) | Anchor |
| `00:03–00:06` | 3m | Card 1 + **M1** *Trust Boundaries & Agent Threat Modeling* | Order |
| `00:06–00:21` | 15m | **M2** *Enforcing Environment & Approval Boundaries* (Hands-On Lab) | Order |
| `00:21–00:22` | 1m | Card 2 *(Order → Discipline)* | Transition |
| `00:22–00:25` | 3m | **M3** *Security Testing in Agentic CI/CD Pipelines* | Discipline |
| `00:25–00:28` | 3m | **M4** *Untrusted Inputs & Indirect Prompt Injection* | Discipline |
| `00:28–00:29` | 1m | Card 3 *(Untrusted input → Lab)* | Transition |
| `00:29–00:44` | 15m | **M5** *Exploiting & Mitigating Prompt Injection* (Hands-On Lab) | Discipline |
| `00:44–00:45` | 1m | Card 4 *(Entering Part 2: Integrity)* | Transition |
| `00:45–00:48` | 3m | **M6** *Package Verification & Slopsquatting Defense* | Integrity |
| `00:48–01:03` | 15m | **M7** *Hardening the LLM & Agent Supply Chain* (Hands-On Lab) | Integrity |
| `01:03–01:05` | 2m | **Card 5 Micro-Break** *(Build → Runtime Integrity)* | Reset |
| `01:05–01:20` | 15m | **M8** *Execution Logging & Audit Telemetry (CWE-778)* (Hands-On Lab) | Integrity |
| `01:20–01:22` | 2m | **Card 6** *(Integrity → Neutrality)* | Transition |
| `01:22–01:37` | 15m | **M9** *Circuit Breakers for Runaway Consumption & Loops* (Hands-On Lab) | Neutrality |
| `01:37–01:40` | 3m | **M10** *Independent Verification of AI-Authored Code* | Neutrality |
| `01:40–01:42` | 2m | **Card 7** *(Close + Go Deeper)* | Wrap-Up |

### Option B — Two-Block Split *(44 min + 60 min)*

- **Block 1 (44 min):** Lesson 0 (3m) + Card 1 + M1–M2 (18m) + Card 2 (1m) + M3–M4 (6m) + Card 3 (1m) + M5 (15m). *Ends on the Prompt Injection lab win.*
- **Block 2 (60 min):** 2m Block 1 recap + Card 4 (1m) + M6–M7 (18m) + Card 5 micro-break (2m) + M8 (15m) + Card 6 Neutrality intro (2m) + M9 (15m) + M10 (3m) + Card 7 wrap-up (2m).

---

## 5. Four-Pillar Self-Check & Go-Deeper Map

### 5.1 Four-Pillar Self-Check
- [ ] **Order:** Before writing agent code, I named its 6 components, mapped trust boundaries, and verified it obeys the **Rule of Two** (never Sensitive Data + Untrusted Input + Unvalidated Actions in one scope).
- [ ] **Discipline:** Automated pipeline gates scan prompts, tool definitions, secrets, and dependencies — and every external document, issue, or tool output is treated as **untrusted input**.
- [ ] **Integrity:** Agent-suggested packages and downstream LLM components are verified before install/deploy, and every prompt, response, and tool call writes structured execution telemetry.
- [ ] **Neutrality:** Neither an agent nor I trust its own confidence — runaway behavior is stopped by automated **circuit breakers**, and AI-authored code or high-risk actions pass **independent verification** before merge or execution.

### 5.2 Mapping to the Full O.D.I.N. / OWASP SPVS Workshops & Code

| 90-Min Pillar & Modules | Deep-Dive Workshop | Runnable Repo Asset | What It Adds |
| :--- | :--- | :--- | :--- |
| **Order** (M1–M2) | [Workshop 1 (SPVS L1)](workshop_1_level_1_order_discipline.md) | [`O.D.I.N. - The Framework...md`](O.D.I.N.%20-%20The%20Framework%20for%20Securing%20Agentic%20Applications.md), [`vulnerable_agent_example.py`](vulnerable_agent_example.py) | Formal STRIDE-for-Agents templates, Rule of Two patterns, and scoped ephemeral delegation |
| **Discipline** (M3–M5) | [Workshop 1 (SPVS L1)](workshop_1_level_1_order_discipline.md) & [Workshop 2 (SPVS L2)](workshop_2_level_2_discipline_integrity.md) | [`sast_pipeline_scanner.py`](sast_pipeline_scanner.py), [`dast_redteam_runner.py`](dast_redteam_runner.py), [`pipeline_spvs.yml`](pipeline_spvs.yml) | AST SAST for prompts/tools, automated DAST red-team suite, deterministic Pre/Post hooks |
| **Integrity** (M6–M8) | [Workshop 2 (SPVS L2)](workshop_2_level_2_discipline_integrity.md) & [Workshop 3 (SPVS L3)](workshop_3_level_3_integrity_neutrality.md) | [`agent_runtime.py`](agent_runtime.py) (`AuditLogger`), [`odin_audit_log.jsonl`](odin_audit_log.jsonl), [`pipeline_spvs.yml`](pipeline_spvs.yml) | Hermetic builds, SLSA Level 3 Cosign signing, SHA-256 hash-chained tamper-evident audit receipts |
| **Neutrality** (M9–M10) | [Workshop 3 (SPVS L3)](workshop_3_level_3_integrity_neutrality.md) | [`agent_runtime.py`](agent_runtime.py) (`CircuitBreakerManager`), [`peer_review_evaluator.py`](peer_review_evaluator.py) | Loop/cost/mutation/HITL circuit breakers, Multi-Model Peer Review evaluator (≥ 0.85 gate), drift monitoring |

> **Scope note:** Platform-level controls — **SLSA Level 3 provenance, hermetic builds, cryptographic attestation of runtime images, and automated multi-model peer-review infrastructure** — are practiced in Workshops 2–3 and the CI pipeline, not crammed into the 90-minute introductory path.

**Powered by [OWASP SPVS](https://github.com/OWASP/www-project-spvs) by Cameron Walters and the great folks at [OWASP Las Vegas](https://owasp.org/www-chapter-las-vegas/).**

<p align="center">
  <a href="https://github.com/mattreya/ODIN"><img src="raiolabsllc.png" alt="Raiolabs LLC" height="90" /></a>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://github.com/OWASP/www-project-spvs"><img src="owasp_spvs_logo.png" alt="OWASP SPVS" height="90" /></a>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://owasp.org/www-chapter-las-vegas/"><img src="owasp_las_vegas_logo.jpeg" alt="OWASP Las Vegas Chapter" height="90" /></a>
</p>
