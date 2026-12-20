from llama_cpp_standalone_client import LlamaStandaloneClient, ask


def offline_assistant():
    """Simple offline AI chat bot using llama.cpp"""
    print("Starting offline assistant...")
    
    # Initialize client
    client = LlamaStandaloneClient()
    
    # Get available models
    models = client.get_available_models()
    if not models:
        print("Error: No models available. Make sure llama.cpp server is running at http://127.0.0.1:9931/v1")
        return
    
    model = models[0]
    print(f"Using model: {model}")
    
    while True:
        try:
            prompt = input("User: ")
            response = client.chat(model, [
                {"role": "system", "content": "You are a helpful AI assistant."},
                {"role": "user", "content": prompt},
            ])
            print(f"\nAssistant: {response}")
        except KeyboardInterrupt:
            print("\nShutting down offline assistant...")
            break
        except Exception as e:
            print(f"Error: {e}")
            break

if __name__ == "__main__":
    offline_assistant()