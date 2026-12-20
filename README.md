# LocalAIProjects

Local AI inference projects using llama.cpp and opencode.

## Setup Instructions

### Prerequisites

- Python 3.8+
- Git
- CUDA-capable GPU (for faster inference) or CPU-only setup

### llama.cpp Setup

#### Installation

1. **Install llama-cpp-python library:**

```bash
pip install llama-cpp-python
```

2. **Download models for laptop (32GB DDR5):**

The Offline Assistant supports these lightweight models optimized for laptop hardware:

- **Llama 3.1 8B (Q4_K_M)** - Default, balanced performance
  - Download: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct/resolve/main/Meta-Llama-3.1-8B-Instruct.Q4_K_M.gguf
  
- **Gemma 2 9B (Q4_K_M)** - Alternative option
  - Download: https://huggingface.co/google/gemma-2-9b-it/resolve/main/gemma-2-9b-it.Q4_K_M.gguf
  
- **Phi-3 Mini 3.8B (Q4_K_M)** - Lightest option
  - Download: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct/resolve/main/Phi-3-mini-4k-instruct.Q4_K_M.gguf

3. **Place models in the project directory:**

```bash
# Example: Place all models in the project root
llama3.1:8b.gguf
gemma2:9b.gguf
phi-3:mini.gguf
```

#### Desktop Setup (RTX 3060 12GB)

For desktop with RTX 3060, you can also use:

- **Qwen 3.5 9B** - Recommended for desktop
  - Download: https://huggingface.co/Qwen/Qwen3.5-9B/resolve/main/qwen3.5-9b.Q4_K_M.gguf

### opencode Setup

#### Installation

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

#### Usage

opencode provides various tools for AI-assisted development:

- **Session management:** Create isolated workspaces for different projects
- **MCP servers:** Connect to various AI services and tools
- **Code generation:** Generate and edit code with AI assistance
- **Web browsing:** Research and gather information using the integrated browser

### Model Selection Guide

**For Laptop (32GB DDR5):**
- Use `llama3.1:8b` for general tasks (balanced speed/quality)
- Use `phi-3:mini` for faster responses or limited RAM
- Use `gemma2:9b` for specific use cases

**For Desktop (RTX 3060 12GB):**
- Use `qwen3.5-9b` for best performance

## Projects

### Offline Assistant

A local AI chatbot that runs offline using llama.cpp.

**Location:** `Local-AIChatbot/`

**Features:**
- Multiple model support (3 models optimized for laptop)
- Offline operation
- GUI interface
- Thread-safe inference

**Usage:**

```bash
cd Local-AIChatbot
python OfflineHandler.py  # CLI mode
python GUIOfflineAI.py    # GUI mode
```

### Server App

A simple server that interfaces with llama.cpp models.

**Location:** `ServerApp.py`

**Usage:**

```bash
python ServerApp.py
```

Connect to the server at port 54783.

## Architecture

### llama.cpp Client (`llama_cpp_client.py`)

The central inference client that:

- Loads multiple models with different quantizations
- Supports both desktop and laptop hardware
- Provides a simple `ask()` function for inference
- Includes model download links

### Offline Assistant

- **GUIOfflineAI.py:** Graphical interface for chat
- **OfflineHandler.py:** Handles inference requests
- Uses `llama_cpp_client.py` for all model interactions

## Troubleshooting

### Model Loading Issues

- **Error:** "Could not open model"
  - Ensure the model file exists in the project directory
  - Check the model file is not corrupted

- **Error:** "CUDA out of memory"
  - Use a smaller model or reduce batch size
  - Try CPU-only mode: `llama_cpp_client.py` supports CPU inference

### Performance Issues

- **Slow inference:**
  - Ensure GPU drivers are up to date
  - Use quantized models (Q4_K_M, Q8_0, etc.)
  - Reduce context size if needed

### Installation Issues

- **Import errors:**
  ```bash
  pip install --upgrade llama-cpp-python
  ```

- **Platform-specific errors:**
  - Check that you're using a compatible platform
  - Consider using a virtual environment

## License

MIT License - see LICENSE file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
