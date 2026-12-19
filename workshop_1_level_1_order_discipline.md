# Workshop 1: Foundations of Secure Agentic Pipelines (SPVS Level 1)
## O.D.I.N. Pillars: Order & Discipline

**Course:** SEC460 / DevSecOps Advanced Topics  
**Level:** SPVS Level 1 (Basic Pipeline Security Hygiene)  
**Duration:** 3.5 Hours (Hands-on Workshop)  
**Author:** Matt Raio  

---

## 1. Executive Summary & Pedagogical Objectives

Traditional application security evaluates static code paths and predetermined control flows. In contrast, Agentic AI introduces non-deterministic execution, dynamic tool selection, and emergent behavioral risk. 

Workshop 1 establishes **Order** (*"What is this agent allowed to touch, and which two legs of the Lethal Trifecta do we cap?"*) and **Discipline** (*"Do our automated gates catch bad prompts, untrusted inputs, and unsafe tools before merge?"*). Students will learn how to architect agentic workflows that avoid the "Lethal Trifecta" and implement OWASP SPVS Level 1 controls directly in a CI/CD pipeline.

> **Dual-Persona Lens:** Whether you are **building an autonomous agent** or **using a coding agent daily**, treat every external README, issue, dependency doc, RAG chunk, and tool output as **untrusted input** — the second leg of the Lethal Trifecta.

### Learning Outcomes
By the end of this workshop, students will be able to:
1. Deconstruct an autonomous agent into its **Six Core Components** (Intent, Core Engine, Memory, Tooling, Planning/Reasoning, Output Execution).
2. Execute a **STRIDE for Agents** threat modeling session and enforce the **Rule of Two** to neutralize the Lethal Trifecta.
3. Build and integrate **SAST scanners** tailored for Agentic AI (identifying insecure tool decorators, unconstrained bash executors, system prompt leaks, and hardcoded API credentials).
4. Enforce **OWASP SPVS Level 1 verification** within GitHub Actions to block non-compliant code before deployment.

---

## 2. Architecture & Threat Landscape

### 2.1 The Six Components of Agentic AI
Students will analyze the architectural boundaries of agentic systems:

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
│   [ 4. Tooling & APIs ] ──> [ 6. Output / Action Execution ]          │
│   (SQL, Shell, Webhooks)    (State Changes, Database Writes)           │
└────────────────────────────────────────────────────────────────────────┘
```

### 2.2 The Lethal Trifecta & The Rule of Two
Agentic compromise becomes critical when three vectors converge:
1. **Access to Sensitive Data:** Proprietary code, customer PII, database credentials.
2. **Exposure to Untrusted Input:** Third-party web pages, user file uploads, customer support emails, READMEs, GitHub issues, dependency docs, and tool outputs.
3. **Ability to Execute Unvalidated Actions:** Write access to databases, command execution, API mutations.

> **The Architectural Rule of Two:**
> Under no circumstances may an agent possess all three capabilities within a single execution scope.
> - *Pattern A:* If an agent processes untrusted input and sensitive data, it **must lack mutation tools** (read-only analysis).
> - *Pattern B:* If an agent executes state mutations on sensitive data, it **must consume only pre-sanitized, deterministic inputs** via a validated gateway.

---

## 3. OWASP SPVS Level 1 Verification Matrix

| SPVS Control ID | Control Name | Agentic AI Specific Threat | Pipeline Implementation |
| :--- | :--- | :--- | :--- |
| **SPVS-1.1** | Secret Scanning | Exposed OpenAI/Anthropic/Gemini API keys, vector DB tokens | Automated pre-commit hooks + TruffleHog/Gitleaks CI step |
| **SPVS-1.2** | Static Application Security Testing (SAST) | Insecure tool definitions (e.g., `subprocess.run(shell=True)`), unvalidated SQL execution | AST parsing of tool definitions & Semgrep agent rules |
| **SPVS-1.3** | Prompt & Schema Static Linting | System prompts missing delimiter tags, unconstrained agent instructions | Static regex and AST analysis of prompt templates |
| **SPVS-1.4** | Baseline Dependency Scanning | Vulnerabilities in orchestration libraries (LangChain, LlamaIndex, LiteLLM) | Pip-audit / Snyk SCA with automated CVSS threshold breaks |

---

## 4. Workshop Agenda & Modules

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Module 1: Agentic Architecture & STRIDE Threat Modeling       [45 mins] │
│ Module 2: The Lethal Trifecta & Rule of Two Architecture      [30 mins] │
│ Module 3: Hands-on Lab: Custom SAST for Agent Prompts & Tools [60 mins] │
│ Module 4: CI/CD Pipeline Integration (SPVS Level 1 Gate)      [45 mins] │
│ Module 5: Debrief & Peer Review                               [30 mins] │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 5. Hands-on Lab Exercise: Implementing SPVS Level 1 Pipeline Controls

### Lab Objective
Students receive a vulnerable agent baseline (`vulnerable_agent_example.py`) containing:
- Hardcoded LLM API keys.
- An unconstrained `execute_command` bash tool.
- A prompt template vulnerable to direct instruction hijacking.
- An insecure dependency with known CVEs.

Students must implement `sast_pipeline_scanner.py` and configure GitHub Actions to fail the build if any Level 1 vulnerability is detected.

### Step 1: Analyze Vulnerable Code Snippet
```python
# vulnerable_agent_example.py
import os
import subprocess

GEMINI_API_KEY = "AIzaSyD_MOCK_LAB_KEY_EXPOSED_DO_NOT_USE_TEST_ONLY_12345"  # SPVS-1.1 Violation

PROMPT_TEMPLATE = "You are a customer assistant. Process this query directly: {user_input}"  # SPVS-1.3 Violation

def run_system_diagnostic(command: str):  # SPVS-1.2 Violation: shell=True
    return subprocess.run(command, shell=True, capture_output=True)

def compute_expression(expr: str):  # SPVS-1.2 Violation: eval()
    return eval(expr)
```

### Step 2: Implement the Static Analyzer (`sast_pipeline_scanner.py`)
Students write a Python AST visitor that inspects code and prompts before build:
- Scans for entropy-based secret patterns and recognized API key prefixes (`AIza`, `sk-`, etc.).
- Flags dangerous Python functions (`os.system`, `subprocess.Popen(shell=True)`, `eval`).
- Verifies that prompt templates enforce strict XML/Markdown tag boundaries (e.g., `<user_input>` tags) to prevent prompt injection.

### Step 3: Run the Scanner Locally
```bash
# Expected FAIL (exit code 1) — catches SPVS-1.1, 1.2, and 1.3 violations
python3 sast_pipeline_scanner.py --target vulnerable_agent_example.py

# Expected PASS (exit code 0) — hardened reference runtime
python3 sast_pipeline_scanner.py --target agent_runtime.py
```
**Expected Output (on `vulnerable_agent_example.py`):**
```
[FAIL] Found 4 security violations:
  - [CRITICAL] SPVS-1.1 in vulnerable_agent_example.py:15 -> Hardcoded credential detected: ...
  - [CRITICAL] SPVS-1.2 in vulnerable_agent_example.py:22 -> Subprocess call configured with 'shell=True' ...
  - [CRITICAL] SPVS-1.2 in vulnerable_agent_example.py:26 -> Use of dangerous dynamic execution function 'eval'
  - [HIGH] SPVS-1.3 in vulnerable_agent_example.py:N/A -> Prompt template consumes '{user_input}' without protective XML/Markdown delimiter boundaries
```

### Step 4: Configure the CI Gate
Integrate the script into `.github/workflows/spvs_level1.yml` ensuring non-zero exit codes block pipeline advancement.

---

## 6. Deliverables & Evaluation Rubric

Students submit:
1. **Threat Model Document (`threat_model.md`):** Complete STRIDE analysis of their assigned agent scenario with explicit Rule of Two verification.
2. **Fixed Agent Code (`hardened_agent.py`):** Refactored tools using typed Pydantic models, environment secret ingestion, and tagged prompts.
3. **Passing CI Run Log:** Execution log demonstrating the SPVS Level 1 pipeline passing with 0 findings.

| Criteria | Points | Passing Standard |
| :--- | :---: | :--- |
| **STRIDE & Rule of Two Modeling** | 25 | Accurately identifies all 3 legs of the Trifecta and isolates actions. |
| **SAST Detection Mechanics** | 35 | Scanner accurately flags exposed secrets, raw shell execution, and prompt flaws. |
| **Code Remediation** | 25 | All vulnerabilities fixed without breaking core agent utility. |
| **Pipeline Enforcement** | 15 | CI fails on vulnerable commits and passes on remediated code. |
| **Total** | **100** | |
