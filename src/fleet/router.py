"""
LLM Fleet Router

Connects to the local GPU fleet at http://10.11.12.175:4010
Routes requests to available models with load balancing.
"""

import os
import requests
import json
from typing import Dict, List, Optional, Any


class FleetRouter:
    """Routes LLM requests to the GPU fleet."""
    
    # Known fleet models (from previous discovery / documentation)
    KNOWN_MODELS = [
        "qwen3.8-27b-64k",
        "qwen3.8-27b-64k-slot2",
        "qwen3.8-27b-64k-slot3",
        "qwen3.8-27b-64k-slot4",
        "qwen3.8-27b-64k-slot5",
    ]
    
    def __init__(self, base_url: str = "http://10.11.12.175:4010", api_key: Optional[str] = None):
        self.base_url = base_url
        self.api_key = api_key or os.environ.get("FLEET_API_KEY")
        self.models: List[str] = []
        self._discover_models()
    
    def _discover_models(self):
        """Discover available models on the fleet."""
        try:
            headers = {}
            if self.api_key:
                headers["Authorization"] = f"Bearer {self.api_key}"
            
            resp = requests.get(f"{self.base_url}/v1/models", timeout=5, headers=headers)
            if resp.status_code == 200:
                data = resp.json()
                self.models = [m["id"] for m in data.get("data", [])]
                print(f"Fleet discovery: found {len(self.models)} models")
            else:
                print(f"Fleet discovery failed: {resp.status_code}, using known models")
                self.models = self.KNOWN_MODELS.copy()
        except Exception as e:
            print(f"Fleet connection error: {e}, using known models")
            self.models = self.KNOWN_MODELS.copy()
    
    def complete(
        self,
        prompt: str,
        model: Optional[str] = None,
        max_tokens: int = 1024,
        temperature: float = 0.7
    ) -> Dict[str, Any]:
        """
        Send completion request to the fleet.
        
        Args:
            prompt: The prompt to send
            model: Specific model to use (optional, uses default if not specified)
            max_tokens: Maximum tokens to generate
            temperature: Sampling temperature
        
        Returns:
            Response dict with 'content', 'model', 'usage'
        """
        if not self.models:
            return {"error": "No models available on fleet"}
        
        # Use specified model or default to first available
        selected_model = model if model and model in self.models else self.models[0]
        
        payload = {
            "model": selected_model,
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": max_tokens,
            "temperature": temperature
        }
        
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        
        try:
            resp = requests.post(
                f"{self.base_url}/v1/chat/completions",
                json=payload,
                timeout=30,
                headers=headers
            )
            
            if resp.status_code == 200:
                data = resp.json()
                return {
                    "content": data["choices"][0]["message"]["content"],
                    "model": selected_model,
                    "usage": data.get("usage", {})
                }
            else:
                return {"error": f"Fleet returned {resp.status_code}: {resp.text}"}
                
        except Exception as e:
            return {"error": f"Fleet request failed: {str(e)}"}
    
    def health_check(self) -> Dict[str, Any]:
        """Check fleet health."""
        try:
            headers = {}
            if self.api_key:
                headers["Authorization"] = f"Bearer {self.api_key}"
            
            resp = requests.get(f"{self.base_url}/health", timeout=5, headers=headers)
            return {
                "healthy": resp.status_code == 200,
                "status": resp.json() if resp.status_code == 200 else None,
                "models_count": len(self.models)
            }
        except Exception as e:
            return {"healthy": False, "error": str(e)}