# LocalAIProjects

Local AI inference projects using llama.cpp with Python standard library (no llama-cpp-python dependency).

## Architecture Overview

This project provides two distinct modes:

1. **Laptop Mode (Offline Assistant)** - Standalone Python assistant that talks to llama.cpp server at `http://127.0.0.1:9931/v1`. Works completely offline without Wi-Fi or connection to desktop.
2. **Desktop Mode (Optional)** - Llama tray + OpenCode integration for enhanced development workflow.

## Setup Instructions

### Prerequisites

- Python 3.8+
- Git
- llama.cpp server running at `http://127.0.0.1:9931/v1`

### Laptop Mode Setup (Offline Assistant)

This mode requires NO llama-cpp-python dependency and works completely offline.

#### llama.cpp Server Setup

1. **Build and run llama.cpp server:**

   ```bash
   # Build llama.cpp
   git clone https://github.com/ggerganov/llama.cpp
   cd llama.cpp
   make

   # Download and place a model (e.g., llama3.1:8b.Q4_K_M.gguf) in llama.cpp directory
   # Then run server:
   ./main -m ./llama3.1:8b.Q4_K_M.gguf -c 4096 --server --port 9931
   ```

2. **Available models for laptop (32GB DDR5):**

   The Offline Assistant supports these lightweight models optimized for laptop hardware:

   - **Llama 3.1 8B (Q4_K_M)** - Default, balanced performance
     - Download: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct/resolve/main/Meta-Llama-3.1-8B-Instruct.Q4_K_M.gguf
   
   - **Gemma 2 9B (Q4_K_M)** - Alternative option
     - Download: https://huggingface.co/google/gemma-2-9b-it/resolve/main/gemma-2-9b-it.Q4_K_M.gguf
   
   - **Phi-3 Mini 3.8B (Q4_K_M)** - Lightest option
     - Download: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct/resolve/main/Phi-3-mini-4k-instruct.Q4_K_M.gguf

3. **Configure Python client:**

   The Python client uses standard library only (no llama-cpp-python dependency). It connects to llama.cpp server at `http://127.0.0.1:9931/v1`.

   Available models are fetched dynamically from the `/v1/models` endpoint.

### Desktop Mode Setup (Optional)

For desktop with RTX 3060 (12GB VRAM), you can enhance the experience with:

#### Llama Tray (Optional)

- Provides system tray access to llama.cpp models
- Allows quick model switching and status monitoring

#### OpenCode Setup (Optional)

For enhanced development workflow with OpenCode IDE:

1. **Install opencode CLI:**

   ```bash
   pip install opencode
   ```

2. **Configure environment:**

   ```bash
   # Set up OpenCode environment
   opencode setup
   ```

3. **Install MCP servers:**

   ```bash
   opencode mcp install
   ```

#### Desktop Models

For desktop with RTX 3060 12GB, you can also use:

- **Qwen 3.5 9B (Q4_K_M)** - Recommended for desktop
  - Download: https://huggingface.co/Qwen/Qwen3.5-9B/resolve/main/qwen3.5-9b.Q4_K_M.gguf

### Model Selection Guide

**For Laptop (32GB DDR5) - Offline Mode:**
- Use `llama3.1:8b` for general tasks (balanced speed/quality)
- Use `phi-3:mini` for faster responses or limited RAM
- Use `gemma2:9b` for specific use cases

**For Desktop (RTX 3060 12GB) - Optional Enhanced Mode:**
- Use `qwen3.5-9b` for best performance

## Projects

### Offline Assistant (Laptop Mode)

A local AI chatbot that runs completely offline using llama.cpp server via HTTP.

**Location:** `Local-AIChatbot/`

**Features:**
- Multiple model support (models fetched from `/v1/models` endpoint)
- Completely offline operation (no Wi-Fi required)
- GUI interface with markdown rendering
- Thread-safe inference with background processing
- Single unified client pattern (no llama-cpp-python dependency)

**Usage:**

```bash
cd Local-AIChatbot
python GUIOfflineAI.py    # GUI mode (recommended)
# or use the server at http://127.0.0.1:9931/v1
```

**How it works:**
1. llama.cpp server runs standalone (built with CMake/Make)
2. Python client connects via HTTP to `http://127.0.0.1:9931/v1`
3. Models are fetched from `/v1/models` endpoint (not hardcoded)
4. All inference happens through the llama.cpp server

### Server App

A simple HTTP server that interfaces with llama.cpp models.

**Location:** `ServerApp.py`

**Usage:**

```bash
python ServerApp.py
```

Connect to the server at port 54783.

## Unified Client Pattern

All Python files use the same client pattern for consistency:

```python
from llama_cpp_standalone_client import LlamaStandaloneClient

client = LlamaStandaloneClient()
response = client.chat(model_id, messages)
```

This pattern is used in:
- `OfflineHandler.py` - Offline assistant handler
- `OfflineAssistant.py` - Command-line assistant
- `ServerApp.py` - HTTP server
- `ClientApp.py` - Desktop client
- `Jarvis-Codename/Interface.py` - Jarvis Codename interface

## Key Differences: Laptop vs Desktop Mode

| Feature | Laptop Mode | Desktop Mode |
|---------|-------------|--------------|
| llama-cpp-python | **Not required** | Optional |
| Offline capability | **Fully offline** | Optional |
| Network dependency | Only to local server | Can use external |
| OpenCode/Llama tray | **Not required** | Optional |
| Model loading | HTTP requests | Direct loading |

## Architecture

### llama.cpp Standalone Client (`llama_cpp_standalone_client.py`)

The central inference client that:
- Uses Python standard library only (no llama-cpp-python)
- Connects to llama.cpp server via HTTP
- Fetches available models from `/v1/models` endpoint
- Provides simple `chat()` and `ask()` functions

### Offline Assistant Components

- **GUIOfflineAI.py:** Graphical interface for chat
- **OfflineHandler.py:** Handles inference requests
- **OfflineAssistant.py:** Command-line interface
- **ServerApp.py:** HTTP server wrapper

## Troubleshooting

### Server Connection Issues

- **Error:** "Connection refused"
  - Ensure llama.cpp server is running at `http://127.0.0.1:9931`
  - Check: `curl http://127.0.0.1:9931/v1`

- **Error:** "Could not get models"
  - Verify server is running and accessible
  - Check `/v1/models` endpoint returns model list

### Model Loading Issues

- **Error:** "Model not found in /v1/models"
  - Ensure model is loaded in llama.cpp server
  - Check model file exists in llama.cpp directory

- **Error:** "CUDA out of memory"
  - Use a smaller model or reduce batch size
  - Try CPU-only mode: `./main -m MODEL --cpu`

### Performance Issues

- **Slow inference:**
  - Ensure GPU drivers are up to date
  - Use quantized models (Q4_K_M, Q8_0, etc.)
  - Reduce context size if needed
  - Verify llama.cpp server is using GPU: `./main -m MODEL --gpu-layers 99`

### Import Errors

- **Error:** "No module named 'requests'"
  ```bash
  pip install requests
  ```

- **Error:** "ModuleNotFoundError"
  - Ensure Python path includes project root
  - Run from project directory or add to PATH

## License

MIT License - see LICENSE file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
