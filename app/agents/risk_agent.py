import json
from app.agents.base_agent import BaseAgent
from app.services.llm_service import llm_service

class RiskAgent(BaseAgent):
    def __init__(self):
        super().__init__(llm_service=llm_service)

    def _execute(self, context: str, patient_id: str):
        system_prompt = """You are the HCOS Risk Agent. Assess clinical risk factors (Readmission, Complications).
        Output MUST be valid JSON:
        {
          "insight": "High risk of readmission due to missed medication.",
          "reasoning_steps": ["Analyzed adherence", "Checked vitals"],
          "confidence_score": 0.82
        }"""
        
        raw_llm_response = self.llm.run_inference(prompt=f"Patient Data:\n{context}", system_prompt=system_prompt)
        
        try:
            parsed = json.loads(raw_llm_response)
            insight = parsed.get("insight", "Risk assessment complete.")
            reasoning = parsed.get("reasoning_steps",[])
            confidence = float(parsed.get("confidence_score", 0.8))
        except json.JSONDecodeError:
            insight = raw_llm_response
            reasoning =["Failed to parse risk structured output."]
            confidence = 0.5
            
        return insight,[], reasoning, confidence

risk_agent = RiskAgent()