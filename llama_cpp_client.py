"""
llama-cpp-python client for local LLM inference.
Supports multiple models with llama-cpp-python bindings.
"""

import os
from typing import Optional, Dict, Any

# Try to import llama-cpp-python
try:
    from llama_cpp import Llama
    LLAMA_CPP_AVAILABLE = True
except ImportError:
    LLAMA_CPP_AVAILABLE = False
    print("Warning: llama-cpp-python not installed. Run: pip install llama-cpp-python")


# Model configurations optimized for different hardware
MODEL_CONFIGS = {
    "llama3.1:8b": {
        "description": "Llama 3.1 8B (Q4_K_M) - Best balance of quality and speed",
        "default": True,
    },
    "gemma2:9b": {
        "description": "Gemma 2 9B (Q4_K_M) - Compact, high-quality reasoning",
        "default": False,
    },
    "phi-3:mini": {
        "description": "Phi-3 Mini 3.8B (Q4_K_M) - Fastest inference, lightweight",
        "default": False,
    },
}


class LlamaClient:
    """LLM client using llama-cpp-python bindings."""
    
    def __init__(
        self,
        model_name: str = "llama3.1:8b",
        model_path: Optional[str] = None,
        n_ctx: int = 4096,
        n_threads: Optional[int] = None,
    ):
        """
        Initialize the Llama client.
        
        Args:
            model_name: Name of the model (from MODEL_CONFIGS)
            model_path: Full path to the GGUF file (optional, will search models directory)
            n_ctx: Context window size (default: 4096)
            n_threads: Number of CPU threads for inference (auto-detected if None)
        """
        if not LLAMA_CPP_AVAILABLE:
            raise ImportError("llama-cpp-python is not installed. Run: pip install llama-cpp-python")
        
        if model_name not in MODEL_CONFIGS:
            available = ", ".join(MODEL_CONFIGS.keys())
            raise ValueError(f"Invalid model_name '{model_name}'. Available: {available}")
        
        self.model_name = model_name
        self.model_config = MODEL_CONFIGS[model_name]
        self._llm: Optional[Llama] = None
        
        # Determine model path
        self._model_path = model_path or self._find_model_path(model_name)
        
        if not self._model_path:
            raise FileNotFoundError(
                f"Model '{model_name}' not found. "
                f"Expected path: {self._model_path or 'unknown'}\n"
                f"Please download the model from: {self._get_model_source()}"
            )
        
        # Initialize Llama
        self._llm = Llama(
            model_path=str(self._model_path),
            n_ctx=n_ctx,
            n_threads=n_threads,
            verbose=False,
        )
        
        print(f"✓ Loaded model: {self.model_config['description']}")
        print(f"  Path: {self._model_path}")
    
    def _find_model_path(self, model_name: str) -> Optional[str]:
        """Find the GGUF file path for the model."""
        possible_paths = [
            f"models/{model_name}.gguf",
            f"models/{model_name}.Q4_K_M.gguf",
            f"models/{model_name}.q4_k_m.gguf",
            f"models/{model_name}.Q5_K_M.gguf",
            f"models/{model_name}.q5_k_m.gguf",
        ]
        
        for path in possible_paths:
            if os.path.exists(path):
                return path
        
        return None
    
    def _get_model_source(self) -> str:
        """Get the download URL for the model."""
        sources = {
            "llama3.1:8b": "https://huggingface.co/martynski/Llama-3.1-8B-GGUF/tree/main",
            "gemma2:9b": "https://huggingface.co/BerkeleyNLP/Gemma-2-9B-GGUF/tree/main",
            "phi-3:mini": "https://huggingface.co/microsoft/Phi-3-mini-128k-instruct/tree/main",
        }
        return sources.get(self.model_name, "https://huggingface.co/models")
    
    def ask(self, prompt: str, max_tokens: int = 512, temperature: float = 0.7) -> str:
        """
        Generate a response to the prompt.
        
        Args:
            prompt: User input
            max_tokens: Maximum tokens to generate
            temperature: Sampling temperature (0.0-1.0)
        
        Returns:
            Model response as string
        """
        if self._llm is None:
            raise RuntimeError("Llama client not initialized. Call __init__ first.")
        
        # System prompt for consistent behavior
        messages = [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt},
        ]
        
        # Build the prompt
        system_prompt = messages[0]["content"]
        user_prompt = messages[1]["content"]
        full_prompt = f"{system_prompt}\n{user_prompt}"
        
        # Generate response
        response = self._llm(
            full_prompt,
            max_tokens=max_tokens,
            temperature=temperature,
            stop=["\n\n"],
        )
        
        return response["choices"][0]["text"]
    
    def chat(self, messages: list) -> str:
        """
        Process a conversation history.
        
        Args:
            messages: List of dicts with 'role' and 'content' keys
        
        Returns:
            Model response as string
        """
        if self._llm is None:
            raise RuntimeError("Llama client not initialized.")
        
        # Build full prompt from conversation
        full_prompt = ""
        for msg in messages:
            role = msg.get("role", "user")
            content = msg.get("content", "")
            full_prompt += f"[{role}]: {content}\n"
        
        response = self._llm(
            full_prompt,
            max_tokens=512,
            temperature=0.7,
        )
        
        return response["choices"][0]["text"]
    
    def get_model_info(self) -> Dict[str, Any]:
        """Get information about the loaded model."""
        if self._llm is None:
            return {"error": "Model not loaded"}
        
        return {
            "name": self.model_name,
            "description": self.model_config["description"],
            "default": self.model_config.get("default", False),
            "model_path": str(self._model_path),
        }
    
    def unload(self):
        """Unload the model from memory."""
        if self._llm is not None:
            del self._llm
            self._llm = None
            print("✓ Model unloaded")


def ask(model_name: str = "llama3.1:8b", prompt: str) -> str:
    """
    Convenience function to ask a model a question.
    
    Args:
        model_name: Model name (from MODEL_CONFIGS)
        prompt: User input
    
    Returns:
        Model response as string
    """
    client = LlamaClient(model_name=model_name)
    return client.ask(prompt)


if __name__ == "__main__":
    # Example usage
    print("=" * 60)
    print("Llama.cpp Python Client")
    print("=" * 60)
    print("\nAvailable models:")
    for name, config in MODEL_CONFIGS.items():
        default_marker = " (default)" if config.get("default") else ""
        print(f"  - {name}: {config['description']}{default_marker}")
    
    print("\n" + "=" * 60)
    print("Example conversation:")
    print("=" * 60)
    
    # Example usage
    client = LlamaClient(model_name="llama3.1:8b")
    response = client.ask("What is agentic programming? Explain in simple terms.")
    print("\nResponse:")
    print(response)
    
    client.unload()
