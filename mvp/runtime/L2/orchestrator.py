"""
L2 Orchestrator: The Cognitive Control Loop.
Governs the execution of tasks via Planning, Strategy Selection, and Critique.
"""
import uuid
import json
import os
from typing import Dict, Any, List
import mvp.runtime.runner as l1_runner
from mvp.runtime.types import RunSpec, RunResult, Message, TraceEvent
from mvp.runtime.L2.primitives import Planner, Critic, StrategySelector, PlanStep
from mvp.runtime.L4.governance import GovernanceEngine
from mvp.runtime.L2.tools import ToolExecutor
from mvp.runtime.L3.metacognitive_observer import MetacognitiveObserver

# L1+L4 Tooling Integration
from mvp.runtime.L1.tools import ToolRegistry
from mvp.runtime.L4.code_auditor import CodeAuditor
from mvp.runtime.L1.genome_loader import GenomeLoader
from pathlib import Path

class L2Orchestrator:
    def __init__(self, run_spec: RunSpec, max_revisions: int = 1, genome: GenomeLoader = None):
        self.run_spec = run_spec
        self.max_revisions = max_revisions
        self.planner = Planner()
        
        # Inject L4 Governance
        self.governance = GovernanceEngine()
        self.critic = Critic(governance=self.governance)
        self.code_auditor = CodeAuditor()
        
        self.selector = StrategySelector()
        
        # Load Genome (Prompts & Policies)
        if genome:
            self.genome = genome
        else:
            genome_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "data", "genome")
            self.genome = GenomeLoader(genome_dir=genome_path)
        
        self.tool_executor = ToolExecutor()
        self.tool_registry = ToolRegistry()
        
        # Inject L3 Metacognitive Observer
        self.metacognitive_observer = MetacognitiveObserver()
        
        # We need to collect events from L2 operations
        self.events: List[Dict[str, Any]] = []

    def run(self) -> RunResult:
        run_id = f"l2_{str(uuid.uuid4())[:8]}"
        
        # Extract prompt from messages (assuming user message is last or first)
        # For MVP, we assume the input spec has the user prompt
        user_prompt = ""
        for m in self.run_spec.messages:
            if m.role == 'user':
                user_prompt = m.content
                break
        
        if not user_prompt:
             user_prompt = "Unknown prompt"

        self._log_event(run_id, "l2_run_started", {"goal": "orchestrate_reasoning", "original_prompt": user_prompt})

        # 1. Select Strategy
        strategy = self.selector.select(user_prompt)
        self._log_event(run_id, "l2_strategy_selected", {"strategy": strategy})

        # 2. Generate Plan
        plan = self.planner.plan(user_prompt)
        self._log_event(run_id, "l2_plan_created", {"steps": [s.description for s in plan]})

        final_content_parts = []
        
        # 3. Execute Plan Loop
        for step in plan:
            self._log_event(run_id, "l2_step_started", {"step_id": step.id, "desc": step.description})
            
            # Prepare L1 input
            step_prompt = f"{user_prompt}\n\nTask Step {step.id}: {step.description}"
            
            # Check if this is a retrieval tool step (Legacy Mock Tool)
            if "retrieve" in step.description.lower() or "search" in step.description.lower():
                tool_name = "retrieve_knowledge" if "knowledge" in step.description.lower() else "search_memory"
                tool_args = {"query": user_prompt, "user_id": "default_user"}
                tool_result = self.tool_executor.execute(tool_name, tool_args)
                step_result = f"Tool Result ({tool_name}):\n{tool_result}"
                revisions = 0
                self._log_event(run_id, "l2_tool_called", {"step_id": step.id, "tool": tool_name, "result": tool_result})
            
            # Check if this is a Calculation/Python step (New L1 Tool Agency) - EXP-0010
            elif "calculate" in step.description.lower() or "python" in step.description.lower() or "solve using code" in step.description.lower():
                self._log_event(run_id, "l2_tool_code_gen_started", {"step_id": step.id})
                
                # 1. Ask L1 to write the code
                # 1. Ask L1 to write the code
                code_prompt = self.genome.get_prompt("l2_python_coder", task_description=step.description)
                
                code_spec = RunSpec(messages=[Message(role="user", content=code_prompt)], model=self.run_spec.model, adapter=self.run_spec.adapter)
                l1_code_res = l1_runner.run(code_spec, base_runs_dir="mvp/runs")
                raw_code = l1_code_res.output_text
                clean_code = self._extract_code(raw_code)
                
                # 2. Audit the Code (L4 Governance)
                audit_result = self.code_auditor.audit_code(clean_code)
                
                if not audit_result["approved"]:
                    step_result = f"Security Audit Failed: {audit_result['reason']} (Risk: {audit_result['risk_level']})"
                    self._log_event(run_id, "l4_audit_fail", {"reason": audit_result['reason']})
                else:
                     # 3. Execute the Tool (L1 Sandbox)
                    python_tool = self.tool_registry.get_tool("python_repl")
                    exec_result = python_tool.execute(clean_code)
                    step_result = f"Tool Execution Result:\n{exec_result}"
                    self._log_event(run_id, "l2_tool_exec_success", {"output": exec_result})
                
                revisions = 0
                
            else:
                # Execute via L1 (Standard Text Generation)
                # Execute via L1 (Standard Text Generation)
                # Enforce Tool Authority in prompt
                tool_authority_prompt = f"{step_prompt}\n{self.genome.get_prompt('l2_tool_authority')}"
                step_result, revisions = self._execute_step_with_revision(tool_authority_prompt, run_id, step.id)
            
            final_content_parts.append(f"[Step {step.id}]: {step_result}")
            
            if revisions > 0:
                 self._log_event(run_id, "l2_step_revised", {
                     "step_id": step.id,
                     "count": revisions,
                     "final_status": "success" if revisions < self.max_revisions else "max_revisions_reached"
                 })

        final_content = "\n\n".join(final_content_parts)
        
        # 4. L3 Metacognitive Audit (The Watcher)
        pass_audit, audit_feedback = self.metacognitive_observer.audit(user_prompt, plan, final_content, trace=self.events) # Pass trace!
        
        if not pass_audit:
            self._log_event(run_id, "l3_metacognitive_override", {"feedback": audit_feedback})
            # Trigger a special high-level revision
            final_content = self._execute_metacognitive_revision(user_prompt, final_content, audit_feedback, run_id)
            self._log_event(run_id, "l2_run_corrected", {"status": "success_after_l3_override"})
        else:
            self._log_event(run_id, "l2_run_completed", {"status": "success"})
        
        # Return a RunResult that aggregates the work
        return RunResult(
            run_id=run_id,
            status="success",
            timing_ms=0, 
            output_text=final_content,
            meta={"l2_strategy": strategy}
        )

    def _extract_code(self, text: str) -> str:
        """Helper to strip markdown code blocks."""
        if "```python" in text:
            return text.split("```python")[1].split("```")[0].strip()
        elif "```" in text:
             return text.split("```")[1].split("```")[0].strip()
        return text.strip()

    def _execute_step_with_revision(self, prompt: str, parent_run_id: str, step_id: int) -> tuple[str, int]:
        """Executes a step with critic-guided revision loop."""
        
        # Initial Attempt
        # We create a new spec for this step
        step_spec = RunSpec(
            messages=[Message(role="user", content=prompt)],
            model=self.run_spec.model,
            adapter=self.run_spec.adapter,
            timeout_s=self.run_spec.timeout_s
        )
        
        # Call L1 Runner
        l1_result = l1_runner.run(step_spec, base_runs_dir="mvp/runs")
        current_response = l1_result.output_text
        
        self._log_event(parent_run_id, "l2_l1_call", {
            "step_id": step_id,
            "l1_run_id": l1_result.run_id,
            "prompt": prompt, 
            "response": current_response
        })

        revisions = 0
        while revisions < self.max_revisions:
            critique = self.critic.critique(prompt, current_response)
            
            if critique is None:
                self._log_event(parent_run_id, "l2_critique_pass", {"step_id": step_id})
                return current_response, revisions
            
            # Failure Case
            self._log_event(parent_run_id, "l2_critique_fail", {"step_id": step_id, "critique": critique})
            
            # Revision Prompt
            revision_prompt = f"{prompt}\n\nCritique: {critique}\nFix the previous response: {current_response}"
            
            # Execute Revision via L1
            rev_spec = RunSpec(
                messages=[Message(role="user", content=revision_prompt)],
                model=self.run_spec.model,
                adapter=self.run_spec.adapter
            )
            l1_rev_result = l1_runner.run(rev_spec, base_runs_dir="mvp/runs")
            current_response = l1_rev_result.output_text
            
            self._log_event(parent_run_id, "l2_revision_generated", {
                "step_id": step_id,
                "l1_run_id": l1_rev_result.run_id,
                "response": current_response,
                "revision_number": revisions + 1
            })
            
            revisions += 1
            
        return current_response, revisions

    def _execute_metacognitive_revision(self, original_prompt: str, content: str, feedback: str, parent_run_id: str) -> str:
        """Performs a global revision based on L3 Metacognitive feedback."""
        
        revision_prompt = (
            f"### CRITICAL MISSION REVISION ###\n"
            f"ORIGINAL REQUEST: {original_prompt}\n\n"
            f"CURRENT FAILED OUTPUT:\n{content}\n\n"
            f"METACGONITIVE AUDIT FEEDBACK: {feedback}\n\n"
            f"The output above FAILED our internal logic audit. You must provide a NEW version that satisfies EVERY constraint of the ORIGINAL REQUEST.\n\n"
            f"RULES FOR REVISION:\n"
            f"1. You MUST include exactly the requested number of steps if specified.\n"
            f"2. You MUST use the requested numbering format (e.g., '1.', '2.', etc.).\n"
            f"3. You MUST still wrap the response in the [Step N] structure required by the system.\n\n"
            f"Example format for 2 steps:\n"
            f"[Step 1]: 1. First step description here...\n"
            f"[Step 2]: 2. Second step description here...\n\n"
            f"Please RE-GENERATE the correct response now."
        )
        
        rev_spec = RunSpec(
            messages=[Message(role="user", content=revision_prompt)],
            model=self.run_spec.model,
            adapter=self.run_spec.adapter
        )
        
        l1_rev_result = l1_runner.run(rev_spec, base_runs_dir="mvp/runs")
        revised_content = l1_rev_result.output_text
        
        self._log_event(parent_run_id, "l3_revision_generated", {
            "l1_run_id": l1_rev_result.run_id,
            "response_snippet": revised_content[:100],
            "feedback_addressed": feedback
        })
        
        return revised_content

    def _log_event(self, run_id: str, event_type: str, metadata: Dict[str, Any]):
        event = {
            "event": event_type,
            "run_id": run_id,
            "timestamp": "2026-01-01T00:00:00", # Placeholder
            **metadata
        }
        self.events.append(event)
        
        # Write to L2 trace file
        run_dir = f"mvp/runs/{run_id}"
        os.makedirs(run_dir, exist_ok=True)
        with open(f"{run_dir}/trace.jsonl", "a") as f:
            f.write(json.dumps(event) + "\n")

