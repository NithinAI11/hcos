from app.agents.clinical_agent import clinical_agent
from app.agents.risk_agent import risk_agent
from app.agents.timeline_agent import timeline_agent
from app.agents.rcm_agent import rcm_agent

class AgentRouter:
    @staticmethod
    def route_task(query_type: str):
        routes = {
            "clinical_review": clinical_agent,
            "risk_assessment": risk_agent,
            "timeline_compression": timeline_agent,
            "rcm_gap_analysis": rcm_agent
        }
        return routes.get(query_type, clinical_agent)

router = AgentRouter()