# RAG LLM System - Setup Guide

This guide will help you set up and run the RAG LLM system for processing PDF and Markdown files.

## Quick Start (5 minutes)

### 1. Clone/Extract Project

```bash
cd c:\Projects\RAG_LLM
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -e .
```

### 4. Get OpenAI API Key

1. Go to https://platform.openai.com/api-keys
2. Create a new API key
3. Copy the key

### 5. Create .env File

Create `c:\Projects\RAG_LLM\.env`:

```
OPENAI_API_KEY=sk-your-key-here
```

Replace `sk-your-key-here` with your actual API key.

### 6. Run the System

```bash
python main.py
```

You should see example queries and results!

## Detailed Setup

### Prerequisites

- Python 3.10 or higher
- OpenAI account with API key
- 2GB free disk space for vector stores

### Step-by-Step Installation

#### Step 1: Virtual Environment

```bash
# Create virtual environment
python -m venv .venv

# Activate (Windows)
.venv\Scripts\activate

# Or activate (macOS/Linux)
source .venv/bin/activate

# You should see (.venv) in your terminal prompt
```

#### Step 2: Install Dependencies

```bash
# Install all project dependencies
pip install -e .

# Or manually:
pip install \
  langchain>=0.1.0 \
  langchain-openai>=0.0.8 \
  langchain-community>=0.0.20 \
  pypdf>=3.17.0 \
  python-dotenv>=1.0.0 \
  faiss-cpu>=1.7.4
```

Verify installation:

```bash
python -c "import langchain; print(langchain.__version__)"
```

#### Step 3: OpenAI API Key

1. Create OpenAI account at https://openai.com/signup
2. Go to https://platform.openai.com/account/api-keys
3. Click "Create new secret key"
4. Copy the key immediately (you won't see it again)
5. Save it somewhere temporarily

#### Step 4: Environment Configuration

Create `.env` file:

```bash
# Using PowerShell
"OPENAI_API_KEY=sk-your-key-here" | Out-File -Encoding UTF8 .env

# Or create manually:
# New file: .env
# Content: OPENAI_API_KEY=sk-your-key-here
```

#### Step 5: Verify Setup

Test the setup:

```bash
python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('API Key Set:', bool(os.getenv('OPENAI_API_KEY')))"
```

Should print: `API Key Set: True`

### Step 6: Test with Sample Documents

The following documents are included:

- `OVERVIEW_RAI.md` - Robotics & AI program overview
- `Program Specific Outcomes.md` - Program outcomes

These are automatically loaded by the RAG system.

Build the vector store:

```bash
python main.py
```

Expected output:

```
2026-03-01 10:15:23,456 - __main__ - INFO - RAG System initialized...
2026-03-01 10:15:24,789 - __main__ - INFO - Loading documents...
2026-03-01 10:15:25,123 - __main__ - INFO - Documents loaded successfully...
...
================================================================================
RAG LLM System - Query Results
================================================================================

Question: What is the Robotics and AI program about?
...
```

## Common Issues & Solutions

### Issue: "ModuleNotFoundError: No module named 'langchain'"

**Solution**: Install dependencies
```bash
pip install -e .
```

### Issue: "OPENAI_API_KEY environment variable not set"

**Solution**: Create `.env` file with your API key
```bash
echo OPENAI_API_KEY=sk-your-key > .env
```

### Issue: "No documents loaded"

**Solution**: Add PDF or MD files to the project directory
```bash
# Copy documents to project root
cp documents/*.pdf .
cp documents/*.md .
```

### Issue: "Invalid API key provided"

**Solution**: Verify your API key
1. Check .env file contains correct key
2. Copy fresh key from https://platform.openai.com/api-keys
3. Recreate .env file

### Issue: "FAISS library not found"

**Solution**: Install FAISS CPU version
```bash
pip install faiss-cpu
```

## Using Your Own Documents

### Add PDF Files

1. Place PDF files in the project directory
2. Run: `python main.py`

Or programmatically:

```python
from main import RAGSystem

rag = RAGSystem()
rag.load_documents_from_directory("./your_documents_folder")
rag.process_documents()

result = rag.query("Your question about the documents")
print(result["answer"])
```

### Add Markdown Files

1. Place `.md` files in the project directory
2. System automatically detects and loads them

### Directory Structure for Documents

```
RAG_LLM/
├── main.py
├── .env
├── document1.pdf
├── document2.md
├── document3.txt
└── subfolder/
    ├── doc4.pdf
    └── doc5.md
```

**Current system loads from project root only. Modify `load_documents_from_directory()` to use subdirectories.**

## Advanced Configuration

### Use Different LLM Models

```python
from main import RAGSystem

# Use GPT-4 for higher quality
rag = RAGSystem(model_name="gpt-4")

# Or other models
rag = RAGSystem(model_name="gpt-3.5-turbo")
```

### Adjust Chunking Parameters

```python
rag = RAGSystem(
    chunk_size=500,      # Smaller chunks
    chunk_overlap=100    # Less overlap
)
```

### Use Better Embeddings

```python
rag = RAGSystem(
    embeddings_model="text-embedding-3-large"  # Better quality
)
```

## Performance Optimization

### For Large Document Collections (1000+ pages)

```python
rag = RAGSystem(
    model_name="gpt-3.5-turbo",
    chunk_size=1500,        # Larger chunks
    chunk_overlap=300,      # More overlap for context
    embeddings_model="text-embedding-3-small"  # Faster
)
```

### For Low Latency Applications

```python
rag = RAGSystem(
    model_name="gpt-3.5-turbo",  # Faster than GPT-4
    chunk_size=800,
    embeddings_model="text-embedding-3-small"
)
```

### For High Accuracy

```python
rag = RAGSystem(
    model_name="gpt-4",
    chunk_size=1000,
    embeddings_model="text-embedding-3-large"
)
```

## Persistence & Scaling

### Save Vector Store

```python
from main import RAGSystem

rag = RAGSystem()
rag.load_documents_from_directory("./documents")
rag.process_documents()

# Save for later
rag.save_vector_store("./my_vector_store")
```

### Load Saved Vector Store

```python
from main import RAGSystem

rag = RAGSystem()
rag.load_vector_store("./my_vector_store")

# Query without reprocessing
result = rag.query("Question")
```

## Production Deployment

### Environment Setup

```bash
# Use production API key
set OPENAI_API_KEY=sk-prod-key

# Configure for production
set CHUNK_SIZE=1000
set NUM_RETRIEVED_DOCS=5
```

### Error Handling

The system includes comprehensive logging:

```python
import logging

# Set log level
logging.getLogger().setLevel(logging.INFO)

# Or for production
logging.getLogger().setLevel(logging.WARNING)
```

### Monitoring

Check logs for:
- Successful document loading
- Embedding creation status
- Query processing times
- Error messages

## Troubleshooting Guide

| Problem | Solution |
|---------|----------|
| API key errors | Verify key in .env, get new key from OpenAI |
| Import errors | Run `pip install -e .` |
| Slow processing | Reduce chunk_size, use smaller model |
| Memory issues | Process fewer documents, reduce chunk_size |
| No results | Ensure documents are loaded and indexed |

## Next Steps

1. ✅ Run `python main.py` to test
2. ✅ Read [README.md](README.md) for full API documentation
3. ✅ Add your own documents
4. ✅ Customize queries and parameters
5. ✅ Deploy to production (optional)

## Support

- Check logs: `ctrl+shift+` in VS Code to view terminal
- Review [README.md](README.md) for advanced features
- Check OpenAI documentation: https://platform.openai.com/docs

---

**Happy RAG-ing!** 🚀
