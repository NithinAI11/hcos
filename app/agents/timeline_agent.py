import json
from app.agents.base_agent import BaseAgent
from app.services.llm_service import llm_service

class TimelineAgent(BaseAgent):
    def __init__(self):
        super().__init__(llm_service=llm_service)

    def _execute(self, context: str, patient_id: str):
        system_prompt = """You are the HCOS Timeline Agent. Compress patient history into chronological events.
        Output MUST be valid JSON:
        {
          "insight": "Patient history spanning 3 years compressed.",
          "reasoning_steps": ["Extracted dates", "Ordered events"],
          "confidence_score": 0.95
        }"""
        
        raw_llm_response = self.llm.run_inference(prompt=f"Patient Data:\n{context}", system_prompt=system_prompt)
        
        try:
            parsed = json.loads(raw_llm_response)
            insight = parsed.get("insight", "Timeline compression complete.")
            reasoning = parsed.get("reasoning_steps",[])
            confidence = float(parsed.get("confidence_score", 0.9))
        except json.JSONDecodeError:
            insight = raw_llm_response
            reasoning = ["Failed to parse structured timeline."]
            confidence = 0.5
            
        return insight,[], reasoning, confidence

timeline_agent = TimelineAgent()