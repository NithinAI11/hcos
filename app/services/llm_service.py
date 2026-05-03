# ===== File: app/services/llm_service.py =====
import os
import time
from typing import List, Dict, Any
from dotenv import load_dotenv
from ollama import Client, ResponseError
from groq import Groq, APIError, RateLimitError
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from app.core.logger import logger
from app.core.config import settings

load_dotenv()

# ==========================================
# 1. Groq Client Adapter (With Multi-Model Cascade)
# ==========================================
class GroqClient:
    """High-Speed Inference via Groq with Fallback Logic."""
    def __init__(self):
        self.api_key = settings.GROQ_API_KEY
        if not self.api_key:
            logger.warning("GROQ_API_KEY missing. Groq Client disabled.")
        self.client = Groq(api_key=self.api_key)
        
        # Cascading fallback list: Start with the smartest model, fall back to faster/different ones
        self.models =[
            "llama-3.3-70b-versatile", # Best at formatting/JSON
            "llama-3.1-8b-instant",
            "mixtral-8x7b-32768"
        ]

    @retry(
        retry=retry_if_exception_type((Exception,)), # Catch ALL exceptions for maximum resilience
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=6)
    )
    def generate(self, prompt: str, system_prompt: str = "") -> str:
        messages =[]
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        last_error = None
        for model_name in self.models:
            try:
                logger.info(f"Calling Groq API via model: {model_name}")
                response = self.client.chat.completions.create(
                    model=model_name,
                    messages=messages,
                    temperature=0.1
                    # REMOVED response_format={"type": "json_object"} 
                    # This prevents the hard 400 error. We will handle broken JSON via self-correction.
                )
                return response.choices[0].message.content
            except Exception as e:
                logger.warning(f"Groq Model {model_name} failed: {str(e)}")
                last_error = e
                continue # Try the next model in the fallback list
        
        # If ALL models in the list fail, raise the error to trigger Tenacity retry
        raise last_error

# ==========================================
# 2. Ollama Cloud Adapter (Gemma 2 9b)
# ==========================================
class CloudOllamaAdapter:
    def __init__(self):
        self.api_key = settings.OLLAMA_API_KEY
        self.client = Client(
            host="https://ollama.com",
            headers={"Authorization": f"Bearer {self.api_key}"}
        )

    def generate(self, prompt: str, system_prompt: str = "") -> str:
        cloud_model_name = "gemma2:9b" 
        messages =[]
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})
        
        try:
            response = self.client.chat(model=cloud_model_name, messages=messages)
            return response.get("message", {}).get("content", "")
        except Exception as e:
            logger.error(f"Ollama Cloud Error: {str(e)}")
            raise e

# ==========================================
# 3. Unified LLM Service
# ==========================================
class LLMService:
    def __init__(self):
        self.provider = settings.DEFAULT_LLM_PROVIDER
        if self.provider == "groq":
            self.adapter = GroqClient()
        else:
            self.adapter = CloudOllamaAdapter()

    def run_inference(self, prompt: str, system_prompt: str = "", trace_id: str = None) -> str:
        logger.info(f"Initiating LLM inference via {self.provider.upper()}", extra={'trace_id': trace_id})
        return self.adapter.generate(prompt=prompt, system_prompt=system_prompt)

llm_service = LLMService()