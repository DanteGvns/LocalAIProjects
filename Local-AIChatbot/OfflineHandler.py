import os
from llama_cpp_client import LlamaClient, ask
from threading import Thread


def ask_with_thread(model: str, prompt: str) -> str:
    """Ask a question using llama.cpp with threading support."""
    try:
        response = ask(model, prompt)
        return response
    except Exception as e:
        raise Exception(f"Error: {str(e)}")

