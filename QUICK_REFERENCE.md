# RAG LLM Quick Reference

## 🚀 Quick Start (Copy & Paste)

### 1. Setup
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e .
echo OPENAI_API_KEY=sk-your-key > .env
```

### 2. Run
```bash
python main.py
```

---

## 📚 API Quick Reference

### Initialize RAG System
```python
from main import RAGSystem

rag = RAGSystem(
    model_name="gpt-3.5-turbo",
    chunk_size=1000,
    chunk_overlap=200,
    embeddings_model="text-embedding-3-small"
)
```

### Load Documents
```python
# From directory
rag.load_documents_from_directory("./documents")

# Check loaded count
print(len(rag.documents))
```

### Process Documents
```python
# Create embeddings and vector store
rag.process_documents()
```

### Query System
```python
result = rag.query("Your question here")

# Access components
answer = result["answer"]
sources = result["source_documents"]

# Print sources
for doc in sources:
    print(f"{doc['source']}: {doc['content'][:100]}")
```

### Save/Load Vector Store
```python
# Save
rag.save_vector_store("./vector_store")

# Load
rag2 = RAGSystem()
rag2.load_vector_store("./vector_store")
```

---

## 🎯 Common Use Cases

### Use Case 1: Fast Prototyping
```python
rag = RAGSystem(model_name="gpt-3.5-turbo")
rag.load_documents_from_directory(".")
rag.process_documents()
result = rag.query("question")
```

### Use Case 2: High Quality Answers
```python
rag = RAGSystem(
    model_name="gpt-4",
    embeddings_model="text-embedding-3-large"
)
rag.load_documents_from_directory(".")
rag.process_documents()
result = rag.query("question")
```

### Use Case 3: Many Queries (Reuse)
```python
# First time
rag = RAGSystem()
rag.load_documents_from_directory(".")
rag.process_documents()
rag.save_vector_store("./vs")

# Later (skip reprocessing)
rag = RAGSystem()
rag.load_vector_store("./vs")
result = rag.query("question")
```

### Use Case 4: Large Documents
```python
rag = RAGSystem(
    chunk_size=1500,      # Larger chunks
    chunk_overlap=300     # More context
)
rag.load_documents_from_directory(".")
rag.process_documents()
```

---

## ⚙️ Configuration Quick Guide

| Parameter | Value | Use Case |
|-----------|-------|----------|
| model_name | "gpt-3.5-turbo" | Fast, budget-friendly |
| model_name | "gpt-4" | High quality (10x cost) |
| chunk_size | 500 | Small, detailed chunks |
| chunk_size | 1000 | Balanced |
| chunk_size | 1500 | Large, contextual chunks |
| chunk_overlap | 100 | Less context |
| chunk_overlap | 200 | Balanced |
| chunk_overlap | 300 | More context |
| embeddings_model | "text-embedding-3-small" | Fast, cheap |
| embeddings_model | "text-embedding-3-large" | Better quality |

---

## 🔍 Debugging

### Check Loaded Documents
```python
rag.load_documents_from_directory(".")
print(f"Loaded: {len(rag.documents)} documents")
for doc in rag.documents[:3]:
    print(f"- {doc.metadata}")
```

### Check Vector Store Size
```python
rag.process_documents()
print(f"Vector store ready: {rag.vector_store is not None}")
```

### Test Query
```python
result = rag.query("test")
if "error" in result:
    print(f"Error: {result['error']}")
else:
    print(f"Success: {len(result['answer'])} chars")
    print(f"Sources: {len(result['source_documents'])} docs")
```

---

## 📊 Cost Estimation

### Per 1000 API Calls:
- Query (gpt-3.5-turbo): ~$2.00
- Query (gpt-4): ~$30.00
- Embeddings (small): $0.02
- Embeddings (large): $0.13

### To Reduce Costs:
1. Use gpt-3.5-turbo (5-10x cheaper)
2. Save/reuse vector stores
3. Batch queries
4. Use smaller embedding model

---

## 📁 File Types Supported

✅ **Supported:**
- PDF files (.pdf)
- Markdown files (.md)
- Text files (.txt)

❌ **Not Supported (needs custom loader):**
- DOCX files
- PPT files
- Excel files
- HTML files

---

## 🆘 Common Errors & Solutions

| Error | Solution |
|-------|----------|
| "OPENAI_API_KEY not set" | Create .env: `OPENAI_API_KEY=sk-xxx` |
| "No documents loaded" | Add PDF/MD files to directory |
| "Vector store not initialized" | Call `process_documents()` first |
| "Model not found" | Use valid model: gpt-3.5-turbo or gpt-4 |
| "Invalid API key" | Get new key from openai.com/account/api-keys |
| "Rate limited" | Reduce queries or use bigger batch sizes |
| "Out of memory" | Reduce chunk_size or process fewer docs |

---

## 📖 Documentation Files

- `README.md` - Full documentation
- `SETUP.md` - Detailed setup guide
- `examples.py` - Working code examples
- `main.py` - Source code with docstrings

---

## 💡 Pro Tips

1. **Save vector stores** to avoid re-processing
2. **Use gpt-3.5-turbo** by default, upgrade to gpt-4 if needed
3. **Match chunk_size to document type** (technical=smaller, narrative=larger)
4. **Monitor costs** with OpenAI dashboard
5. **Test with small doc sets** before processing large collections
6. **Use search_kwargs={"k": 4-8}** to control retrieval depth

---

## 🔗 Useful Links

- OpenAI API: https://platform.openai.com
- LangChain Docs: https://python.langchain.com
- FAISS: https://github.com/facebookresearch/faiss
- PyPDF: https://github.com/py-pdf/PyPDF

---

**Version:** 0.1.0  
**Last Updated:** March 1, 2026
