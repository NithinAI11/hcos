# ===== File: app/agents/clinical_agent.py =====
import json
import re
from app.agents.base_agent import BaseAgent
from app.services.llm_service import llm_service
from app.core.logger import logger

def resilient_json_parse(text: str, attempt: int = 1) -> dict:
    """Extracts JSON block robustly and attempts self-correction if broken."""
    try:
        # Use Regex to aggressively find the JSON block even if LLM adds conversation
        match = re.search(r'\{.*\}', text, re.DOTALL)
        clean_text = match.group(0) if match else text.strip()
        
        return json.loads(clean_text)
    except json.JSONDecodeError as e:
        if attempt > 2: 
            raise e
        logger.warning(f"JSON Parse failed. Triggering Self-Correction.")
        correction_prompt = f"Fix this JSON syntax. Output ONLY valid JSON starting with {{ and ending with }}. Do not output any conversational text.\n\n{text}"
        fixed_text = llm_service.run_inference(prompt=correction_prompt, system_prompt="You are an automated JSON repair utility.")
        return resilient_json_parse(fixed_text, attempt + 1)

class ClinicalAgent(BaseAgent):
    def __init__(self):
        super().__init__(llm_service=llm_service)

    def _execute(self, context: str, patient_id: str, history: list = None):
        system_prompt = """You are an elite Attending Physician in a top-tier hospital. Write directly as a doctor documenting a professional patient chart.
        
        CRITICAL RULES:
        1. NEVER use phrases like "Based on the records", "As an AI", "Here is the report".
        2. Escape ALL newlines as \\n and double quotes as \\" inside the JSON string values.
        3. Provide moderate, realistic clinical depth for each section.
        
        OUTPUT ONLY VALID JSON matching this structure exactly:
        {
          "executive_summary": "### 1. PATIENT SUMMARY & TRAJECTORY\\n(Write summary here)\\n\\n### 2. CLINICAL HISTORY & HPI\\n(Write history here)\\n\\n### 3. COMPREHENSIVE DIAGNOSTIC ASSESSMENT\\n(Write assessment here)\\n\\n### 4. EVIDENCE-BASED TREATMENT PROTOCOL\\n(Write plan here)\\n\\n### 5. RISK STRATIFICATION & CARE PLAN\\n(Write risks here)",
          "clinical_findings":[{"finding": "Diagnosis", "severity": "High", "implication": "Clinical impact"}],
          "relationships":[{"entity": "A", "related_to": "B", "nature": "C"}],
          "suggested_queries": ["Investigate [Condition]"],
          "reasoning_steps": ["Cross-referenced labs with history"],
          "confidence_score": 0.95
        }"""
        
        history_str = ""
        if history:
            history_str = "PREVIOUS CONVERSATION HISTORY:\n"
            for h in history:
                history_str += f"[{h.get('role', 'user').upper()}]: {h.get('content', '')}\n"
                
        user_prompt = f"{history_str}\n\nPatient {patient_id} Data:\n{context}"
        
        try:
            raw_response = self.llm.run_inference(prompt=user_prompt, system_prompt=system_prompt)
            parsed = resilient_json_parse(raw_response)
            return (
                parsed,[], 
                parsed.get("reasoning_steps",[]), 
                parsed.get("confidence_score", 0.95)
            )
        except Exception as e:
            logger.error(f"ClinicalAgent Terminal Error: {e}")
            error_data = {
                "executive_summary": "### SYSTEM EXCEPTION\nAn error occurred while synthesizing the dossier. Please retry.",
                "clinical_findings":[], "relationships":[], "suggested_queries": ["Retry baseline review"],
                "reasoning_steps":[f"Error: {str(e)}"], "confidence_score": 0.0
            }
            return error_data, [], ["Parsing Error", "Self-Correction Exhausted"], 0.0

clinical_agent = ClinicalAgent()