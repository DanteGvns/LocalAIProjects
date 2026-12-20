from datetime import datetime
from parseEvent import parseEvent
from llama_cpp_standalone_client import LlamaStandaloneClient


# set model to try
llmModel = "qwen2.5-coder:3b"

# Get the current date and time
currentDatetime = datetime.now().strftime("%m/%d/%Y %H:%M")
eventString = "I have a meeting with the college of computing on the 4th at 11:30am"

#Build our full formatted message for the LLM
eventMessage = "(Todays date/time is: " + currentDatetime +" )" + "Event to parse: " + eventString

def main():
    #see what date/time we are working with for debugging
    print(currentDatetime)
    
    # Initialize client
    client = LlamaStandaloneClient()
    
    # Get available models
    models = client.get_available_models()
    if not models:
        print("Error: No models available. Make sure llama.cpp server is running at http://127.0.0.1:9931/v1")
        return
    
    model = models[0] if llmModel not in models else llmModel
    print(f"Using model: {model}")
    
    #call the llm to parse our event string
    # Assuming parseEvent expects (model, message) and calls chat internally
    response = client.chat(model, [
        {"role": "system", "content": "You are Jarvis, an AI assistant. Parse the event string and extract date/time information."},
        {"role": "user", "content": eventMessage},
    ])
    print(response)

if __name__ == "__main__":
    main()
