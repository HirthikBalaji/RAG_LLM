# Getting Started with Local AI Models

## 🚀 Super Quick Start (10 Minutes)

### Step 1: Install Ollama (3 minutes)
```
👉 Visit: https://ollama.ai
👉 Click Download
👉 Run the installer
👉 Launch Ollama (you'll see the icon in system tray)
```

### Step 2: Download a Model (5 minutes, first time only)
```bash
# Open terminal and run:
ollama pull llama2

# Wait for download (~4GB)
# You'll see download progress
```

### Step 3: Run RAG System (2 minutes)
```bash
# In project directory
cd c:\Projects\RAG_LLM

# Activate environment
.venv\Scripts\activate

# Install dependencies (one-time)
pip install -e .

# Run!
python main.py
```

**That's it!** 🎉

---

## ✅ What You'll See

When you run `python main.py`, you should see:

```
================================================================================
RAG LLM SYSTEM - LOCAL AI MODELS (OLLAMA)
================================================================================

Checking Ollama availability...
INFO - RAG System initialized...
INFO - Loading documents...
INFO - Loaded: OVERVIEW_RAI.md
INFO - Loaded: Program Specific Outcomes.md
INFO - Loaded: RAI_2024.pdf
INFO - Creating embeddings...
INFO - Creating vector store...

================================================================================
RAG LLM SYSTEM - QUERY RESULTS (Using Local Ollama)
================================================================================

Question: What is the Robotics and AI program about?
...
Answer: The Robotics and AI program is an advanced undergraduate...
```

---

## ❌ Troubleshooting

### Problem: "Cannot connect to Ollama"

**Solution**: Make sure Ollama is running
```bash
# Check if Ollama is in system tray
# If not, open terminal and run:
ollama serve

# Keep that terminal open
```

### Problem: "Model 'llama2' not found"

**Solution**: Download the model
```bash
ollama pull llama2

# Wait for it to complete
# You'll see: "✓ Model downloaded"
```

### Problem: Slow performance (waiting 30+ seconds)

**Solution**: Use faster model
```bash
ollama pull mistral

# In Python:
rag = RAGSystem(model_name="mistral")
```

### Problem: "Out of memory"

**Solution**: Use smaller model
```bash
ollama pull orca-mini

# In Python:
rag = RAGSystem(model_name="orca-mini")
```

---

## 🎯 Usage Examples

### Example 1: Ask a Question
```bash
python main.py
# Will automatically run example queries
```

### Example 2: Custom Script
```python
from main import RAGSystem

# Create RAG system
rag = RAGSystem(model_name="llama2")

# Load your documents
rag.load_documents_from_directory(".")

# Process them
rag.process_documents()

# Ask anything!
result = rag.query("What is this about?")
print(result["answer"])
```

### Example 3: Try Different Models
```python
from main import RAGSystem

# Use fast model (Mistral)
rag = RAGSystem(model_name="mistral")
rag.load_documents_from_directory(".")
rag.process_documents()

# Same usage, just faster!
result = rag.query("Your question")
print(result["answer"])
```

---

## 📊 Model Comparison

| Model | Download | Speed | Quality | Best For |
|-------|----------|-------|---------|----------|
| **llama2** ⭐ | 4GB | Medium | Excellent | Default choice |
| **mistral** | 4GB | ⚡ Fast | Very Good | Speed |
| **zephyr** | 4GB | Fast | Excellent | Complex questions |
| **orca-mini** | 2GB | ⚡⚡ Very fast | Good | Low resource |

**Recommendation**: Start with `llama2`, upgrade if too slow

---

## 🔗 Copy & Paste Templates

### Template 1: Basic Usage
```python
from main import RAGSystem

rag = RAGSystem()
rag.load_documents_from_directory(".")
rag.process_documents()

question = "What is this document about?"
result = rag.query(question)
print(result["answer"])
```

### Template 2: Multiple Questions
```python
from main import RAGSystem

rag = RAGSystem(model_name="llama2")
rag.load_documents_from_directory(".")
rag.process_documents()

questions = [
    "What is this about?",
    "Summarize the main points",
    "What are the key concepts?"
]

for q in questions:
    result = rag.query(q)
    print(f"Q: {q}")
    print(f"A: {result['answer']}\n")
```

### Template 3: Save for Reuse
```python
from main import RAGSystem

# First time
rag = RAGSystem()
rag.load_documents_from_directory(".")
rag.process_documents()
rag.save_vector_store("./my_docs")

# Next time (skip processing)
rag = RAGSystem()
rag.load_vector_store("./my_docs")
result = rag.query("Question")
```

---

## 📚 Next Steps

1. ✅ Run `python main.py` - verify everything works
2. ✅ Read [OLLAMA_SETUP.md](OLLAMA_SETUP.md) - detailed guide
3. ✅ Read [README.md](README.md) - full API documentation
4. ✅ Try [examples.py](examples.py) - more code samples
5. ✅ Add your own documents and start querying!

---

## 💡 Pro Tips

1. **Keep Ollama running** - Start it once, it stays in system tray
2. **First inference is slow** - Model loads into memory (2-10 sec), then gets faster
3. **GPU helps** - If you have NVIDIA GPU, Ollama auto-detects it
4. **Save vector stores** - Process docs once, query many times
5. **Try mistral** if llama2 is slow - Same quality, faster

---

## 🆘 Still Stuck?

### Verify Ollama Installation
```bash
# These should work:
ollama --version
ollama list
curl http://localhost:11434/api/tags
```

### Check Python Setup
```bash
# Should show your venv
which python  # macOS/Linux
where python  # Windows

# Should show installed packages
pip list | grep langchain
```

### Get Help
- 📖 Full guide: [OLLAMA_SETUP.md](OLLAMA_SETUP.md)
- 💬 Ollama Discord: https://discord.gg/ollama
- 📖 LangChain Docs: https://python.langchain.com

---

**You're all set! 🚀 Start querying your documents with local AI!**
