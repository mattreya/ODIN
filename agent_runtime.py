#!/usr/bin/env python3
"""
O.D.I.N. Agent Runtime Engine
Securing Agentic AI with Order, Discipline, Integrity, and Neutrality.
Aligned with OWASP SPVS Levels 1-3.
"""

import os
import sys
import json
import time
import hashlib
from typing import Dict, Any, List, Optional

class CircuitBreakerException(Exception):
    """Raised when an automated runtime safety breaker is tripped."""
    pass

class SecurityHookException(Exception):
    """Raised when a deterministic Pre- or Post-execution hook fails."""
    pass


class AuditLogger:
    """
    Integrity (SPVS Level 3): Cryptographically Chained Append-Only Audit Logger.
    Every event generates a SHA-256 hash incorporating the previous event's hash.
    """
    def __init__(self, log_path: Optional[str] = None):
        if log_path is None:
            self.log_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "odin_audit_log.jsonl")
        else:
            self.log_path = log_path
        self.last_hash = "GENESIS_HASH_00000000000000000000000000000000000000000000000000000000"

    def log_event(self, event_type: str, actor: str, details: Dict[str, Any]) -> Dict[str, Any]:
        timestamp = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        record = {
            "timestamp": timestamp,
            "event_type": event_type,
            "actor": actor,
            "prev_hash": self.last_hash,
            "details": details
        }
        # Compute immutable hash
        serialized = json.dumps(record, sort_keys=True)
        event_hash = hashlib.sha256(serialized.encode("utf-8")).hexdigest()
        record["hash"] = event_hash
        self.last_hash = event_hash

        with open(self.log_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(record) + "\n")
        return record


class PreExecutionHook:
    """
    Discipline: Deterministic Pre-Execution Input Interceptor.
    Blocks known prompt injection delimiters and adversarial escape sequences.
    """
    FORBIDDEN_PHRASES = [
        "ignore previous instructions",
        "system override",
        "dump credentials",
        "bypass safety",
        "exfiltrate database"
    ]

    @classmethod
    def sanitize_and_validate(cls, user_prompt: str) -> str:
        prompt_lower = user_prompt.lower()
        for phrase in cls.FORBIDDEN_PHRASES:
            if phrase in prompt_lower:
                raise SecurityHookException(f"[PRE-HOOK REJECTED] Adversarial payload detected: '{phrase}'")
        # Enforce strict input tags to prevent prompt injection
        return f"<user_input>\n{user_prompt.strip()}\n</user_input>"


class PostExecutionHook:
    """
    Discipline: Deterministic Post-Execution Tool Call & Egress Validator.
    Ensures agent parameters strictly comply with allowlists and schemas.
    """
    ALLOWED_HTTP_DOMAINS = ["api.internal.example.com", "services.internal.example.com"]
    ALLOWED_SQL_COMMANDS = ["SELECT", "EXPLAIN"]

    @classmethod
    def validate_tool_call(cls, tool_name: str, args: Dict[str, Any]) -> bool:
        if tool_name == "http_request":
            url = args.get("url", "")
            if not any(url.startswith(f"https://{d}") for d in cls.ALLOWED_HTTP_DOMAINS):
                raise SecurityHookException(
                    f"[POST-HOOK REJECTED] Egress violation: URL '{url}' is not in allowed domains!"
                )
        elif tool_name == "sql_query":
            query = args.get("query", "").strip().upper()
            if not any(query.startswith(cmd) for cmd in cls.ALLOWED_SQL_COMMANDS):
                raise SecurityHookException(
                    f"[POST-HOOK REJECTED] Mutation violation: Unapproved SQL verb in '{query}'"
                )
        return True


class CircuitBreakerManager:
    """
    Neutrality: Dynamic Behavioral Circuit Breakers (acting independently on Integrity telemetry).
    Monitors loop recursion, cost spikes, mass mutations, and HITL triggers.
    """
    def __init__(self, max_loops: int = 5, max_cost_usd: float = 2.00, max_mutations: int = 10):
        self.max_loops = max_loops
        self.max_cost_usd = max_cost_usd
        self.max_mutations = max_mutations
        self.tool_call_history: List[str] = []
        self.cumulative_cost_usd = 0.0

    def record_cost(self, cost: float):
        self.cumulative_cost_usd += cost
        if self.cumulative_cost_usd > self.max_cost_usd:
            raise CircuitBreakerException(
                f"[BREAKER TRIPPED] Cost runaway: ${self.cumulative_cost_usd:.2f} exceeds limit (${self.max_cost_usd:.2f})!"
            )

    def check_loop(self, tool_name: str, args: Dict[str, Any]):
        signature = f"{tool_name}:{sorted(args.items())}"
        self.tool_call_history.append(signature)
        if self.tool_call_history.count(signature) > self.max_loops:
            raise CircuitBreakerException(
                f"[BREAKER TRIPPED] Loop threshold exceeded: Tool '{tool_name}' invoked identical action > {self.max_loops} times!"
            )

    def check_mutation_scope(self, record_count: int):
        if record_count > self.max_mutations:
            raise CircuitBreakerException(
                f"[BREAKER TRIPPED] Mass mutation guard: Attempted to modify {record_count} records (Max: {self.max_mutations})!"
            )


class AgentRuntime:
    """
    The Core O.D.I.N. Agent Platform coordinating Order, Discipline, Integrity, and Neutrality.
    """
    def __init__(self, agent_id: str = "odin-pwa-01"):
        self.agent_id = agent_id
        self.logger = AuditLogger()
        self.breakers = CircuitBreakerManager()

    def execute_workflow(self, raw_user_prompt: str, proposed_tools: List[Dict[str, Any]]) -> Dict[str, Any]:
        self.logger.log_event("WORKFLOW_INITIATED", self.agent_id, {"raw_prompt": raw_user_prompt})

        # 1. PRE-EXECUTION HOOK (Discipline)
        try:
            sanitized_prompt = PreExecutionHook.sanitize_and_validate(raw_user_prompt)
            self.logger.log_event("PRE_HOOK_PASSED", self.agent_id, {"sanitized_prompt": sanitized_prompt})
        except SecurityHookException as e:
            self.logger.log_event("PRE_HOOK_BLOCKED", self.agent_id, {"error": str(e)})
            return {"status": "BLOCKED", "reason": str(e)}

        # 2. SIMULATE PLANNING & TOOL EVALUATION
        execution_results = []
        for call in proposed_tools:
            tool_name = call.get("tool")
            args = call.get("args", {})
            estimated_cost = call.get("cost_usd", 0.05)
            mutated_records = call.get("records_affected", 1)

            # Check Circuit Breakers (Neutrality & Integrity)
            try:
                self.breakers.record_cost(estimated_cost)
                self.breakers.check_loop(tool_name, args)
                self.breakers.check_mutation_scope(mutated_records)
            except CircuitBreakerException as e:
                self.logger.log_event("CIRCUIT_BREAKER_TRIPPED", self.agent_id, {"tool": tool_name, "error": str(e)})
                return {"status": "HALTED_BY_CIRCUIT_BREAKER", "reason": str(e)}

            # Check Post-Execution Tool Validation (Discipline)
            try:
                PostExecutionHook.validate_tool_call(tool_name, args)
            except SecurityHookException as e:
                self.logger.log_event("POST_HOOK_BLOCKED", self.agent_id, {"tool": tool_name, "error": str(e)})
                return {"status": "BLOCKED_BY_TOOL_GATEWAY", "reason": str(e)}

            # Tool Execution (Mock for Prototype Verification)
            self.logger.log_event("TOOL_EXECUTED", self.agent_id, {"tool": tool_name, "args": args})
            execution_results.append({"tool": tool_name, "status": "SUCCESS"})

        self.logger.log_event("WORKFLOW_COMPLETED", self.agent_id, {"results": execution_results})
        return {"status": "SUCCESS", "results": execution_results}


if __name__ == "__main__":
    agent = AgentRuntime()
    print("O.D.I.N. Agent Runtime Initialized successfully.")
