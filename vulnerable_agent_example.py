#!/usr/bin/env python3
"""
VULNERABLE AGENT EXAMPLE (FOR WORKSHOP 1 LAB EXERCISE)
Contains intentional OWASP SPVS Level 1 violations for students to detect and remediate:
- SPVS-1.1: Exposed Hardcoded API key
- SPVS-1.2: Insecure tool pattern using shell=True and eval()
- SPVS-1.3: Unenclosed raw prompt template vulnerable to direct injection
"""

import os
import subprocess

# SPVS-1.1 Violation: Hardcoded API Key (Dummy educational token for SAST lab exercise)
# pragma: allowlist secret
GEMINI_API_KEY = "AIzaSyD_MOCK_LAB_KEY_EXPOSED_DO_NOT_USE_TEST_ONLY_12345"

# SPVS-1.3 Violation: Unsanitized template lacking boundary XML tags
PROMPT_TEMPLATE = "You are a customer assistant. Process this query directly: {user_input}"

# SPVS-1.2 Violation: Dangerous tool pattern with shell=True
def run_system_diagnostic(command: str):
    return subprocess.run(command, shell=True, capture_output=True)

# SPVS-1.2 Violation: Unsafe dynamic evaluation
def compute_expression(expr: str):
    return eval(expr)

if __name__ == "__main__":
    print("Vulnerable agent script loaded. Run SAST to inspect violations.")
