# Ollama Quick Reference Guide

## 🚀 Installation in 60 Seconds

```bash
# 1. Download from https://ollama.ai
# 2. Run installer
# 3. Pull a model:
ollama pull llama2

# 4. Done! Ollama is now running
```

## 📝 Available Models Cheat Sheet

```bash
ollama pull llama2              # ⭐ Recommended - best balance
ollama pull mistral             # ⚡ Fastest
ollama pull zephyr              # 🧠 Most intelligent
ollama pull orca-mini           # 💾 Smallest (~2GB)
ollama pull neural-chat         # 💬 Chat-optimized
ollama pull dolphin-mixtral     # 🚀 Very capable
```

## 🎯 One-Liner Examples

### Basic Query
```python
from main import RAGSystem
rag = RAGSystem()
rag.load_documents_from_directory(".")
rag.process_documents()
print(rag.query("What is this?")["answer"])
```

### Try Different Models
```python
# Fastest
rag = RAGSystem(model_name="mistral")

# Most capable
rag = RAGSystem(model_name="zephyr")

# Smallest
rag = RAGSystem(model_name="orca-mini")
```

### Save & Reuse
```python
# First time
rag = RAGSystem()
rag.load_documents_from_directory(".")
rag.process_documents()
rag.save_vector_store("./vectors")

# Later
rag = RAGSystem()
rag.load_vector_store("./vectors")
result = rag.query("question")
```

## 🛠️ Terminal Commands

```bash
# List installed models
ollama list

# Pull a new model
ollama pull mistral

# Remove a model (free space)
ollama rm llama2

# Run a model interactively
ollama run llama2

# Stop Ollama
# Windows: Quit from system tray
# macOS/Linux: Ctrl+C in terminal
```

## 🔌 Using Remote Ollama

```python
# If Ollama is on another machine
rag = RAGSystem(
    model_name="llama2",
    ollama_host="http://192.168.1.100:11434"
)
```

```bash
# Specify port when running Ollama
OLLAMA_HOST=0.0.0.0:11434 ollama serve
```

## 📊 Model Selection Guide

**Need speed?** → Use `mistral`
```python
rag = RAGSystem(model_name="mistral")  # 2x faster
```

**Need quality?** → Use `zephyr`
```python
rag = RAGSystem(model_name="zephyr")  # Better answersng
```

**Limited resources?** → Use `orca-mini`
```python
rag = RAGSystem(model_name="orca-mini")  # 2GB download
```

**Just starting?** → Use `llama2` (Default)
```python
rag = RAGSystem()  # Uses llama2 by default
```

## ⚡ Performance Optimization

### CPU Only (Default)
```python
rag = RAGSystem(
    model_name="mistral",      # Fastest model
    chunk_size=500,            # Smaller chunks
    chunk_overlap=100
)
```

### GPU (NVIDIA)
```python
# No changes needed! Ollama auto-detects NVIDIA GPU
rag = RAGSystem(model_name="llama2")  # Uses GPU automatically
```

### MacOS with Apple Silicon
```python
# Ollama auto-optimizes for Metal
# No configuration needed, just use normally
rag = RAGSystem(model_name="llama2")
```

## 🐛 Debug Commands

```bash
# Check if Ollama is running
curl http://localhost:11434/api/tags

# Check performance/logs
# See Ollama terminal window for inference times

# Test a model
ollama run llama2 "Hello"

# View Ollama version
ollama --version
```

## 📈 Memory/Speed Tradeoffs

| Config | RAM | Speed | Quality |
|--------|-----|-------|---------|
| llama2 + CPU | 8GB+ | Slow | Best |
| mistral + CPU | 8GB+ | Fast | Very Good |
| orca-mini + CPU | 4GB+ | Very Fast | Good |
| Any + GPU | 4GB+ | 5-10x faster | Same |

## 🌐 Port Numbers

```bash
# Default Ollama port
http://localhost:11434

# Custom port
OLLAMA_HOST=localhost:11435 ollama serve
```

## 💾 Storage Estimates

Models are stored in:
- **Windows**: `C:\Users\[username]\.ollama\models`
- **macOS**: `~/.ollama/models`
- **Linux**: `~/.ollama/models`

Sizes:
- llama2: ~4GB
- mistral: ~4GB
- zephyr: ~4GB
- orca-mini: ~2GB

**Total: Plan for ~20GB free space**

## 🔄 Switching Models Mid-Session

```python
from main import RAGSystem

# Current work with llama2
rag = RAGSystem(model_name="llama2")
rag.load_documents_from_directory(".")
rag.process_documents()

# Switch to mistral (embeddings stay the same)
rag2 = RAGSystem(model_name="mistral")
rag2.load_vector_store("./vector_store")
result = rag2.query("Question")
```

## 🎓 Learning Models

```bash
# Best for beginners
ollama pull llama2              # Well-documented

# Best for advanced users
ollama pull dolphin-mixtral     # Very capable, 26B params

# For specific tasks
ollama pull orca-2              # Scientific reasoning
ollama pull starling-lm         # Extremely accurate answers
```

## 🔗 Useful Links

- **Ollama Home**: https://ollama.ai
- **Model Library**: https://ollama.ai/library
- **GitHub**: https://github.com/jmorganca/ollama
- **Discord**: https://discord.gg/ollama

## ❓ Common Questions

**Q: Is Ollama always free?**  
A: Yes! Ollama models are free and open-source. Only cost is electricity (~$2/month).

**Q: Can I use multiple models?**  
A: Yes! Run Ollama on different ports and connect to each separately.

**Q: Will it work offline?**  
A: Yes! After downloading a model, works completely offline.

**Q: Which model is best for my documents?**  
A: Start with `llama2`. If too slow, try `mistral`. If complex reasoning needed, try `zephyr`.

**Q: Can I use my own model?**  
A: Yes! Create a Modelfile and use `ollama create` command.

## 🚀 Pro Tips

1. **First run is slower** - Model loads into memory (~10-30s), then fast
2. **GPU changes everything** - 10x faster with NVIDIA GPU
3. **Save vector stores** - Generate once, reuse many times
4. **Try multiple models** - Costs nothing, great way to learn
5. **Background task** - Keep Ollama running in system tray

---

**That's it!** You now have everything you need to run local AI models. 🎉

Questions? Check [OLLAMA_SETUP.md](OLLAMA_SETUP.md) or [GETTING_STARTED.md](GETTING_STARTED.md).
