"""
Standalone llama.cpp client using Python standard library only.
No llama-cpp-python dependency - loads GGUF and makes HTTP requests to llama.cpp server.

Target: llama.cpp server at http://127.0.0.1:9931/v1
"""

import json
import requests
from typing import Optional, Dict, Any, List


class LlamaStandaloneClient:
    """
    LLM client using llama.cpp server via HTTP.
    Requires llama.cpp server running at http://127.0.0.1:9931/v1
    """
    
    def __init__(
        self,
        base_url: str = "http://127.0.0.1:9931/v1",
        timeout: int = 120,
    ):
        """
        Initialize the llama.cpp standalone client.
        
        Args:
            base_url: Base URL of the llama.cpp server
            timeout: Request timeout in seconds
        """
        self.base_url = base_url
        self.timeout = timeout
        self._available_models: Optional[List[str]] = None
    
    def get_available_models(self) -> List[str]:
        """
        Get list of available models from the server.
        
        Returns:
            List of model names/IDs available on the server
        """
        try:
            response = requests.get(f"{self.base_url}/models", timeout=self.timeout)
            response.raise_for_status()
            data = response.json()
            return [model["id"] for model in data.get("data", [])]
        except requests.exceptions.RequestException as e:
            print(f"Warning: Could not fetch models from {self.base_url}: {e}")
            return []
    
    def chat(
        self,
        model: str,
        messages: List[Dict[str, str]],
        stream: bool = False,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None,
    ) -> str:
        """
        Send a chat message and get response.
        
        Args:
            model: Model ID to use
            messages: List of chat messages with role and content
            stream: Whether to stream the response
            temperature: Sampling temperature
            max_tokens: Maximum tokens to generate
            
        Returns:
            Response text
        """
        payload = {
            "model": model,
            "messages": messages,
            "temperature": temperature,
        }
        
        if max_tokens is not None:
            payload["max_tokens"] = max_tokens
        
        if stream:
            return self._stream_chat(payload)
        else:
            return self._chat_complete(payload)
    
    def _chat_complete(self, payload: Dict) -> str:
        """Send a non-streaming chat request."""
        response = requests.post(
            f"{self.base_url}/chat",
            json=payload,
            timeout=self.timeout
        )
        response.raise_for_status()
        data = response.json()
        return data.get("message", {}).get("content", "")
    
    def _stream_chat(self, payload: Dict) -> str:
        """Send a streaming chat request and collect full response."""
        response = requests.post(
            f"{self.base_url}/chat",
            json=payload,
            stream=True,
            timeout=self.timeout
        )
        response.raise_for_status()
        
        full_response = ""
        for line in response.iter_lines():
            if line:
                try:
                    data = json.loads(line)
                    content = data.get("choices", [])
                    if content:
                        full_response += content[0].get("delta", {}).get("content", "")
                except json.JSONDecodeError:
                    continue
        
        return full_response
    
    def complete(self, model: str, prompt: str, suffix: str = "", temperature: float = 0.7) -> str:
        """
        Complete a prompt (non-chat mode).
        
        Args:
            model: Model ID to use
            prompt: Prompt to complete
            suffix: Optional suffix to guide completion
            temperature: Sampling temperature
            
        Returns:
            Completion text
        """
        payload = {
            "model": model,
            "prompt": prompt,
            "temperature": temperature,
        }
        
        if suffix:
            payload["suffix"] = suffix
        
        response = requests.post(
            f"{self.base_url}/completion",
            json=payload,
            timeout=self.timeout
        )
        response.raise_for_status()
        data = response.json()
        return data.get("response", "")


# Convenience function for simple chat
def ask(model: str, prompt: str) -> str:
    """
    Simple ask function for quick usage.
    Uses default model configs and system prompt.
    
    Args:
        model: Model ID to use
        prompt: User prompt
        
    Returns:
        Assistant response
    """
    # Default models optimized for different use cases
    default_models = {
        "llama3.1:8b": "Llama 3.1 8B (Q4_K_M) - Best balance of quality and speed",
        "gemma2:9b": "Gemma 2 9B (Q4_K_M) - Compact, high-quality reasoning",
        "phi-3:mini": "Phi-3 Mini 3.8B (Q4_K_M) - Fastest inference, lightweight",
        "qwen2.5:7b": "Qwen2.5 7B (Q4_K_M) - Strong multilingual capabilities",
    }
    
    model_desc = default_models.get(model, f"Model: {model}")
    print(f"Using model: {model_desc}")
    
    messages = [
        {"role": "system", "content": "You are a helpful AI assistant. Provide clear, concise, and accurate responses."},
        {"role": "user", "content": prompt},
    ]
    
    client = LlamaStandaloneClient()
    return client.chat(model, messages)


if __name__ == "__main__":
    # Simple test
    print("Testing llama.cpp standalone client...")
    print("Make sure llama.cpp server is running at http://127.0.0.1:9931/v1\n")
    
    # Test getting models
    models = LlamaStandaloneClient().get_available_models()
    print(f"Available models: {models}")
    
    # Test chat
    if models:
        response = ask(models[0], "What is the capital of France?")
        print(f"Response: {response}")
    else:
        print("No models available. Start llama.cpp server first.")
