# ===== File: app/guardrails/safety_filter.py =====
import re
from typing import Dict, Any

class SafetyFilter:
    FORBIDDEN_PATTERNS =[
        r"(?i)you should take",
        r"(?i)my diagnosis is",
        r"(?i)is diagnosed with",
        r"(?i)highly recommend prescribing",
        r"(?i)stop taking your"
    ]

    @classmethod
    def check_input(cls, context: str) -> bool:
        if not context or len(context.strip()) == 0:
            raise ValueError("Empty context provided to system.")
        return True

    @classmethod
    def enforce_output_guard(cls, generated_text: str) -> str:
        for pattern in cls.FORBIDDEN_PATTERNS:
            if re.search(pattern, generated_text):
                return cls._inject_disclaimer(generated_text, violation=True)
        return cls._inject_disclaimer(generated_text, violation=False)

    @staticmethod
    def _inject_disclaimer(text: str, violation: bool) -> str:
        # Markdown blockquote style for beautiful rendering
        base_disclaimer = "\n\n> **HCOS DISCLAIMER:** *This is an AI-generated decision support insight, not a medical diagnosis. Clinician review required.*"
        if violation:
            return text + "\n\n> **BLOCKED BY GUARDRAIL:** *Attempted clinical diagnosis or prescription detected.*\n" + base_disclaimer
        return text + base_disclaimer