import json

class OutputGuard:
    @staticmethod
    def ensure_json(raw_response: str) -> dict:
        """Validates that the LLM actually output JSON."""
        try:
            # Strip markdown formatting if the LLM leaked it
            clean_str = raw_response.replace("```json", "").replace("```", "").strip()
            return json.loads(clean_str)
        except Exception:
            raise ValueError("LLM Output breached JSON schema constraints.")