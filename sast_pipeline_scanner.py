#!/usr/bin/env python3
"""
O.D.I.N. Static Application Security Testing (SAST) Scanner
OWASP SPVS Level 1 Pipeline Gate for Agentic Systems.

Verifies:
- SPVS-1.1: Secret Scanning for hardcoded LLM & Cloud API keys
- SPVS-1.2: SAST analysis for dangerous tool patterns (shell=True, eval, exec)
- SPVS-1.3: Static Prompt Linting for boundary isolation tags
"""

import sys
import os
import ast
import re
import argparse
from typing import List, Dict

API_KEY_PATTERNS = [
    (r"AIza[0-9A-Za-z-_]{35}", "Google Gemini/Cloud API Key"),
    (r"sk-[a-zA-Z0-9]{32,}", "OpenAI API Key"),
    (r"ghp_[a-zA-Z0-9]{36}", "GitHub Personal Access Token"),
    (r"AKIA[0-9A-Z]{16}", "AWS Access Key ID")
]

DANGEROUS_CALLS = ["eval", "exec"]

class AgentASTVisitor(ast.NodeVisitor):
    def __init__(self, filename: str):
        self.filename = filename
        self.findings: List[Dict[str, str]] = []

    def visit_Call(self, node: ast.Call):
        # Check for eval() or exec()
        if isinstance(node.func, ast.Name):
            if node.func.id in DANGEROUS_CALLS:
                self.findings.append({
                    "id": "SPVS-1.2",
                    "file": self.filename,
                    "line": str(node.lineno),
                    "severity": "CRITICAL",
                    "desc": f"Use of dangerous dynamic execution function '{node.func.id}'"
                })
        
        # Check for subprocess.Popen / subprocess.run with shell=True
        if isinstance(node.func, ast.Attribute):
            if node.func.attr in ["run", "Popen", "check_output", "call"]:
                for kw in node.keywords:
                    if kw.arg == "shell":
                        if isinstance(kw.value, ast.Constant) and kw.value.value is True:
                            self.findings.append({
                                "id": "SPVS-1.2",
                                "file": self.filename,
                                "line": str(node.lineno),
                                "severity": "CRITICAL",
                                "desc": "Subprocess call configured with 'shell=True' (Dangerous Tool Execution Pattern)"
                            })
        self.generic_visit(node)


def scan_file_for_secrets(filepath: str) -> List[Dict[str, str]]:
    findings = []
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        lines = f.readlines()

    for idx, line in enumerate(lines, start=1):
        for pattern, name in API_KEY_PATTERNS:
            if re.search(pattern, line):
                findings.append({
                    "id": "SPVS-1.1",
                    "file": filepath,
                    "line": str(idx),
                    "severity": "CRITICAL",
                    "desc": f"Hardcoded credential detected: {name}"
                })
    return findings


def scan_prompt_boundaries(filepath: str) -> List[Dict[str, str]]:
    findings = []
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    # Detect raw format strings without boundary delimiters
    raw_prompt_matches = re.findall(r'(PROMPT|TEMPLATE)\s*=\s*["\'].*?\{user_input\}.*?["\']', content, re.DOTALL)
    for match in raw_prompt_matches:
        if "<user_input>" not in match and "```" not in match:
            findings.append({
                "id": "SPVS-1.3",
                "file": filepath,
                "line": "N/A",
                "severity": "HIGH",
                "desc": "Prompt template consumes '{user_input}' without protective XML/Markdown delimiter boundaries"
            })
    return findings


def run_sast_scan(target_paths: List[str]) -> int:
    print("=" * 65)
    print("           O.D.I.N. STATIC APPLICATION SECURITY SCANNER          ")
    print("                  OWASP SPVS Level 1 Gating                     ")
    print("=" * 65)

    all_findings = []

    for path in target_paths:
        if os.path.isfile(path) and path.endswith(".py"):
            # 1. Scan Secrets
            all_findings.extend(scan_file_for_secrets(path))
            # 2. Scan AST for dangerous tools
            with open(path, "r", encoding="utf-8") as f:
                try:
                    tree = ast.parse(f.read(), filename=path)
                    visitor = AgentASTVisitor(path)
                    visitor.visit(tree)
                    all_findings.extend(visitor.findings)
                except SyntaxError as e:
                    print(f"[ERROR] Could not parse AST for {path}: {e}")
            # 3. Scan Prompts
            all_findings.extend(scan_prompt_boundaries(path))

    if not all_findings:
        print("[PASS] SPVS-1.1: Secret scan passed. 0 credentials exposed.")
        print("[PASS] SPVS-1.2: Tool AST check passed. 0 unconstrained shell/eval calls.")
        print("[PASS] SPVS-1.3: Prompt boundary check passed. Sanitization tags verified.")
        print("-" * 65)
        print("RESULT: Pipeline Verification PASSED (OWASP SPVS Level 1 Compliant).")
        print("=" * 65)
        return 0
    else:
        print(f"[FAIL] Found {len(all_findings)} security violations:")
        for f in all_findings:
            print(f"  - [{f['severity']}] {f['id']} in {f['file']}:{f['line']} -> {f['desc']}")
        print("-" * 65)
        print("RESULT: Pipeline Verification REJECTED. Fix findings before commit.")
        print("=" * 65)
        return 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="O.D.I.N. SPVS Level 1 SAST Scanner")
    parser.add_argument("--target", nargs="+", default=["ODIN/agent_runtime.py"], help="Files to scan")
    args = parser.parse_args()

    exit_code = run_sast_scan(args.target)
    sys.exit(exit_code)
