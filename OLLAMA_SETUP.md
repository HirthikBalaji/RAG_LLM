# Local AI Models Setup Guide

This guide walks you through setting up the RAG system with **Ollama** - local AI models that run entirely on your machine with no API keys required!

## Why Ollama? 🚀

✅ **No API costs** - Local models are free to run  
✅ **Complete privacy** - Your data stays on your machine  
✅ **No internet required** - Works completely offline  
✅ **Fast setup** - Download and run in minutes  
✅ **Flexible models** - Switch between Llama, Mistral, Zephyr, etc.  

## Installation Steps

### Step 1: Download and Install Ollama

1. Visit https://ollama.ai
2. Download the installer for your OS:
   - **Windows**: Download `.exe` installer
   - **macOS**: Download `.dmg` installer  
   - **Linux**: `curl -sSL https://ollama.ai/install.sh | bash`
3. Install and launch Ollama
4. Keep Ollama running in background (system tray icon)

### Step 2: Pull a Local Model

Open a terminal and download a model:

```bash
# Recommended: Llama 2 (7B) - best balance of quality and speed
ollama pull llama2

# OR: Mistral (7B) - fastest, good quality
ollama pull mistral

# OR: Zephyr (7B) - instruction-tuned, very capable
ollama pull zephyr

# OR: Orca Mini (3B) - smallest, fastest
ollama pull orca-mini
```

**First run** will download the model (500MB - 5GB depending on model):
- llama2: ~4GB
- mistral: ~4GB  
- zephyr: ~4GB
- orca-mini: ~2GB

### Step 3: Verify Installation

Test that Ollama is working:

```bash
ollama list
```

Should show installed models:
```
NAME            ID              SIZE    MODIFIED
llama2          78e26419b446    3.8 GB  2 minutes ago
```

### Step 4: Update Your RAG System

The RAG system is already configured for Ollama! Just make sure dependencies are installed:

```bash
# Activate environment
.venv\Scripts\activate

# Install dependencies with Ollama support
pip install -e .
```

## Running the RAG System

### Default (Using Ollama)

```bash
python main.py
```

The system will automatically:
1. Detect Ollama is running
2. Use `llama2` model by default
3. Process your documents
4. Answer queries using local models

### Custom Configuration

```python
from main import RAGSystem

# Use Mistral instead (faster)
rag = RAGSystem(model_name="mistral")

# Or Zephyr (more capable)
rag = RAGSystem(model_name="zephyr")

# Or Orca Mini (lightweight)
rag = RAGSystem(model_name="orca-mini")

rag.load_documents_from_directory(".")
rag.process_documents()
result = rag.query("Your question here")
```

## Available Models

| Model | Size | Speed | Quality | Best For |
|-------|------|-------|---------|----------|
| **llama2** | 7B | Medium | Excellent | General purpose (default) |
| **mistral** | 7B | Very Fast | Very Good | Speed-focused applications |
| **zephyr** | 7B | Fast | Excellent | Complex reasoning |
| **orca-mini** | 3B | Very Fast | Good | Mobile/low-resource |
| **neural-chat** | 7B | Fast | Very Good | Chat applications |

### Download a Model

```bash
# Pull any available model
ollama pull [model-name]

# View all available models on Ollama Registry:
# https://ollama.ai/library
```

## Python API

### List Available Models

```python
from main import RAGSystem, show_available_models

# Show locally installed models
show_available_models()

# Or programmatically
models = RAGSystem.list_available_models()
for model in models:
    print(model['name'])
```

### Initialize with Different Models

```python
from main import RAGSystem

# Use specific model
rag = RAGSystem(
    model_name="mistral",  # Switch model easily
    embeddings_model="all-MiniLM-L6-v2"  # Local embeddings
)

# Then use normally
rag.load_documents_from_directory(".")
rag.process_documents()
result = rag.query("Your question")
```

### Connect to Remote Ollama

If Ollama is running on a different machine:

```python
from main import RAGSystem

rag = RAGSystem(
    model_name="llama2",
    ollama_host="http://192.168.1.100:11434"  # Remote Ollama
)
```

## Performance Tips

### Optimize for Your Hardware

```python
# For CPU-only machines (default)
rag = RAGSystem(
    model_name="orca-mini",  # Smallest model
    embeddings_model="all-MiniLM-L6-v2"
)

# For GPU machines (NVIDIA)
# Ollama auto-detects GPU, no changes needed!
rag = RAGSystem(model_name="llama2")

# For MacOS with Apple Silicon
# Ollama auto-optimizes for Metal
rag = RAGSystem(model_name="mistral")
```

### GPU Acceleration (NVIDIA)

If you have an NVIDIA GPU:

1. Install CUDA toolkit
2. Ollama will auto-detect
3. Run: `ollama serve` (processes faster)

```bash
# Verify GPU is being used
# Check terminal output: "compute capability"
```

### Memory Management

If you get out-of-memory errors:

1. Use smaller model: `ollama pull orca-mini`
2. Reduce context window
3. Use fewer documents for processing

```python
# Reduced memory footprint
rag = RAGSystem(
    model_name="orca-mini",
    chunk_size=500,  # Smaller chunks
    chunk_overlap=100
)
```

## Troubleshooting

### Error: "Cannot connect to Ollama"

**Solution**: Make sure Ollama is running
```bash
# Windows: Check system tray
# Or manually start:
ollama serve

# Then keep terminal open, run Python script in new terminal
```

### Error: "Model 'llama2' not found"

**Solution**: Download the model
```bash
ollama pull llama2

# Verify it's installed
ollama list
```

### Slow Response Times

**Solution**: 
1. Use faster model: `ollama pull mistral`
2. Enable GPU if available
3. Reduce chunk_size for faster processing

```python
rag = RAGSystem(
    model_name="mistral",  # Fastest
    chunk_size=800,
    chunk_overlap=100
)
```

### High Memory Usage

**Solution**: Use smaller model
```bash
ollama pull orca-mini  # Only 3B
```

```python
rag = RAGSystem(model_name="orca-mini")
```

## Switching Between Ollama and OpenAI

The system supports both! To use OpenAI:

```python
from main import RAGSystem
import os

# Set your OpenAI API key
os.environ["OPENAI_API_KEY"] = "sk-your-key"

# Use OpenAI instead of Ollama
rag = RAGSystem(
    model_name="gpt-3.5-turbo",
    use_openai=True
)
```

## Advanced Usage

### Use Custom Model Files

If you trained your own model:

```bash
# Create modelfile
ollama create my-custom-model -f ./Modelfile

# Use it
# In Python:
rag = RAGSystem(model_name="my-custom-model")
```

### Host Multiple Models

```bash
# Terminal 1: Run first instance
ollama serve

# Terminal 2: Different port
OLLAMA_HOST=127.0.0.1:11435 ollama serve
```

```python
from main import RAGSystem

# Use different ports
rag1 = RAGSystem(ollama_host="http://localhost:11434")
rag2 = RAGSystem(ollama_host="http://localhost:11435")
```

### Docker Deployment

```bash
# Run Ollama in Docker
docker run -d -v ollama:/root/.ollama -p 11434:11434 ollama/ollama

# Pull models in container
docker exec -it <container> ollama pull llama2

# Use from Python
rag = RAGSystem(ollama_host="http://localhost:11434")
```

## Cost Analysis

### Ollama (Local) - FREE ✅
- $0 per month for inference
- $0 for API calls
- Only cost: electricity (~$2/month per GPU)

### vs OpenAI API
- gpt-3.5-turbo: $2-5 per 1K queries
- gpt-4: $30+ per 1K queries

**Savings with 100 daily queries:**
- Ollama: ~$60/year (electricity)
- OpenAI: ~$700-3000/year

**ROI breakeven: ~2 weeks of daily use**

## System Requirements

| Component | Minimum | Recommended | Optimal |
|-----------|---------|-------------|---------|
| CPU | 2 cores | 4 cores | 8+ cores |
| RAM | 4 GB | 8 GB | 16 GB |
| Storage | 8 GB | 20 GB | 50 GB |
| GPU | None | 4GB | 8GB+ VRAM |

**Budget Setup:**
- Any 2-3 year old laptop
- 8GB RAM
- 20GB free storage
- Works great!

## Next Steps

1. ✅ [Install Ollama](https://ollama.ai)
2. ✅ Download a model: `ollama pull llama2`
3. ✅ Install dependencies: `pip install -e .`
4. ✅ Run: `python main.py`
5. ✅ Try with your documents!

## Useful Resources

- **Ollama Home**: https://ollama.ai
- **Model Library**: https://ollama.ai/library
- **GitHub**: https://github.com/jmorganca/ollama
- **Discord Community**: https://discord.gg/ollama

---

**Happy local AI-ing!** 🎉
