import re

class InputGuard:
    @staticmethod
    def validate(context: str) -> bool:
        if not context or len(context.strip()) == 0:
            raise ValueError("Input context is empty.")
        if len(context) > 100000:
            raise ValueError("Payload too large. Exceeds max token context.")
        return True