import json
from app.agents.base_agent import BaseAgent
from app.services.llm_service import llm_service

class RCMAgent(BaseAgent):
    def __init__(self):
        super().__init__(llm_service=llm_service)

    def _execute(self, context: str, patient_id: str):
        system_prompt = """You are the HCOS Revenue Cycle Management (RCM) Agent. Detect missing billing codes and care gaps.
        Output MUST be valid JSON:
        {
          "insight": "Missing HCC code for chronic kidney disease.",
          "reasoning_steps":["Cross-referenced labs with billing codes"],
          "confidence_score": 0.89
        }"""
        
        raw_llm_response = self.llm.run_inference(prompt=f"Patient Data:\n{context}", system_prompt=system_prompt)
        
        try:
            parsed = json.loads(raw_llm_response)
            insight = parsed.get("insight", "RCM gap analysis complete.")
            reasoning = parsed.get("reasoning_steps",[])
            confidence = float(parsed.get("confidence_score", 0.9))
        except json.JSONDecodeError:
            insight = raw_llm_response
            reasoning = ["Failed to parse RCM structured output."]
            confidence = 0.5
            
        return insight,[], reasoning, confidence

rcm_agent = RCMAgent()