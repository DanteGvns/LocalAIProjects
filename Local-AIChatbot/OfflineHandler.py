import os
from llama_cpp_standalone_client import LlamaStandaloneClient, ask
from threading import Thread


class OfflineHandler:
    """Handler for offline llama.cpp interactions."""
    
    def __init__(self, model: str = "llama3.1:8b"):
        """
        Initialize the offline handler.
        
        Args:
            model: Model ID to use (must be available on llama.cpp server)
        """
        self.model = model
        self.client = LlamaStandaloneClient()
    
    def get_models(self) -> list:
        """Get list of available models from the server."""
        return self.client.get_available_models()
    
    def ask_with_thread(self, prompt: str) -> str:
        """Ask a question using llama.cpp with threading support."""
        try:
            response = self.client.chat(self.model, [
                {"role": "system", "content": "You are a helpful AI assistant."},
                {"role": "user", "content": prompt},
            ])
            return response
        except Exception as e:
            raise Exception(f"Error: {str(e)}")
    
    def ask(self, prompt: str) -> str:
        """Synchronous version of ask_with_thread."""
        return self.ask_with_thread(prompt)

