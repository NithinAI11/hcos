import re
from typing import List, Dict

class ParserService:
    @staticmethod
    def clean_text(raw_text: str) -> str:
        """Removes PII-like patterns (Stubbed) and normalizes whitespace."""
        # Simple regex to remove SSN/Phone stubs (Production requires robust NLP PII scrubbing)
        text = re.sub(r'\d{3}-\d{2}-\d{4}', '[REDACTED_SSN]', raw_text)
        text = re.sub(r'\+?\d{1,2}?[-.\s]?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}', '[REDACTED_PHONE]', text)
        return " ".join(text.split())

    @staticmethod
    def chunk_document(clean_text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
        """Simple sliding window chunker for vector storage."""
        words = clean_text.split()
        chunks =[]
        for i in range(0, len(words), chunk_size - overlap):
            chunk = " ".join(words[i:i + chunk_size])
            chunks.append(chunk)
        return chunks
        
parser_service = ParserService()