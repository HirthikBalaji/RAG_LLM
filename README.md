# RAG LLM System

A Retrieval-Augmented Generation (RAG) system for processing and querying PDF and Markdown files using **local AI models (Ollama)** - no API keys required!

## Features

- ✅ **Local AI Models** - Use Ollama for completely private, offline inference
- ✅ **No API Keys** - Run entirely on your machine
- ✅ **Load PDF files** - Extract and process PDFs
- ✅ **Load Markdown files** - Process documentation
- ✅ **Local Embeddings** - HuggingFace embeddings (also local)
- ✅ **Vector Storage** - FAISS for fast retrieval
- ✅ **Source Attribution** - Know where answers come from
- ✅ **Save/Load** - Persistent vector stores
- ✅ **OpenAI Fallback** - Optional OpenAI integration
- ✅ **Production Ready** - Logging, error handling, full documentation

## Quick Start (5 Minutes!)

### 1. Install Ollama
```bash
# Download from https://ollama.ai
# Then pull a model:
ollama pull llama2
```

### 2. Setup Project
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e .
```

### 3. Run
```bash
python main.py
```

That's it! No API keys needed. Local models work completely offline.

## Installation

### Prerequisites

- Python 3.10+
- Ollama (download from https://ollama.ai)
- 8GB RAM (16GB recommended)
- 20GB free disk space for models

### Step-by-Step

**1. Install Ollama**
- Download from [ollama.ai](https://ollama.ai)
- Install and run `ollama serve`
- Download a model: `ollama pull llama2`

**2. Clone/Setup Project**
```bash
cd c:\Projects\RAG_LLM
python -m venv .venv
.venv\Scripts\activate
```

**3. Install Python Dependencies**
```bash
pip install -e .
```

**That's all!** No API keys, no configuration needed.

## Usage

### Basic Example

```python
from main import RAGSystem

# Initialize with local Ollama model
rag = RAGSystem(model_name="llama2")

# Load your documents
rag.load_documents_from_directory("./documents")

# Create embeddings and vector store
rag.process_documents()

# Ask questions
result = rag.query("What is this document about?")
print(result["answer"])

# View sources
for doc in result["source_documents"]:
    print(f"From: {doc['source']}")
```

### Run Example Queries

```bash
python main.py
```

### Advanced Configuration

#### Use Faster Model (Mistral)
```python
rag = RAGSystem(model_name="mistral")  # ~2x faster
```

#### Use Lightweight Model (Orca Mini)
```python
rag = RAGSystem(model_name="orca-mini")  # Best for low-resource machines
```

#### Use Most Capable Model (Zephyr)
```python
rag = RAGSystem(model_name="zephyr")  # Most powerful reasoning
```

#### With Different Ollama Host
```python
rag = RAGSystem(
    model_name="llama2",
    ollama_host="http://192.168.1.100:11434"  # Remote Ollama
)
```

#### Fallback to OpenAI (Optional)
```python
import os
os.environ["OPENAI_API_KEY"] = "sk-your-key"

rag = RAGSystem(
    model_name="gpt-3.5-turbo",
    use_openai=True  # Use OpenAI instead of Ollama
)
```

## Available Local Models

| Model | Size | Speed | Quality | Download |
|-------|------|-------|---------|----------|
| **llama2** | 7B | Medium | Excellent | `ollama pull llama2` |
| **mistral** | 7B | ⚡ Fastest | Very Good | `ollama pull mistral` |
| **zephyr** | 7B | Fast | ⭐ Best | `ollama pull zephyr` |
| **orca-mini** | 3B | ⚡⚡ Fastest | Good | `ollama pull orca-mini` |
| **neural-chat** | 7B | Fast | Very Good | `ollama pull neural-chat` |

**Recommended**: `llama2` for best balance, `mistral` for speed

## API Reference

### Initialize RAGSystem

```python
RAGSystem(
    model_name="llama2",                    # Any Ollama model
    chunk_size=1000,                        # Text chunk size
    chunk_overlap=200,                      # Overlap between chunks
    embeddings_model="all-MiniLM-L6-v2",   # Local embeddings
    ollama_host="http://localhost:11434",   # Ollama server URL
    use_openai=False                        # Use OpenAI instead (optional)
)
```

### Methods

#### `load_documents_from_directory(path: str)`
Load PDF and Markdown files from a directory.

#### `process_documents()`
Create embeddings and vector store for QA.

#### `query(question: str) -> dict`
Query the system and get answers with sources.

```python
result = rag.query("Your question")
# Returns:
{
    "question": "Your question",
    "answer": "The answer from the model",
    "source_documents": [
        {
            "content": "Relevant text from document",
            "source": "file.pdf",
            "page": 1
        }
    ]
}
```

#### `save_vector_store(path: str)`
Save vector store to disk for reuse.

#### `load_vector_store(path: str)`
Load previously saved vector store.

#### `list_available_models(ollama_host: str)` (Static)
List all locally downloaded models.

## Project Structure

```
RAG_LLM/
├── main.py                      # Core RAG implementation
├── examples.py                  # Usage examples
├── README.md                    # This file
├── OLLAMA_SETUP.md             # Ollama installation guide
├── SETUP.md                    # General setup guide
├── QUICK_REFERENCE.md          # Quick code snippets
├── requirements.txt            # Python dependencies
├── pyproject.toml             # Project configuration
├── .env.example               # Environment template
├── OVERVIEW_RAI.md            # Sample document
└── Program Specific Outcomes.md # Sample document
```

## How It Works

```
┌─────────────────────────┐
│   Input Documents       │
│  (PDF, MD, TXT files)   │
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐
│  Document Loading       │
│  (PyPDFLoader, etc.)    │
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐
│  Text Chunking          │
│  (Split into parts)     │
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐
│  Create Embeddings      │
│  (HuggingFace Local)    │
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐
│  Vector Store           │
│  (FAISS - Fast Search)  │
└────────────┬────────────┘
             │
             ▼
      Query Processing
             │
      ┌──────┴──────┐
      │             │
      ▼             ▼
 Retrieval      Local LLM
  (FAISS)       (Ollama)
      │             │
      └──────┬──────┘
             │
             ▼
┌─────────────────────────┐
│  Response + Sources     │
│  Attributed Answers     │
└─────────────────────────┘
```

## Costs & Benefits

### Ollama (Local) - ✅ **FREE**
| Aspect | Cost |
|--------|------|
| Inference | $0 |
| API calls | $0 |
| Monthly | ~$2 electricity |
| Privacy | ✅ Complete |
| Offline | ✅ Works offline |

### vs OpenAI API
| Aspect | Cost |
|--------|------|
| Inference | $2-30+ per 1K queries |
| API calls | Commercial pricing |
| Monthly | $100+ |
| Privacy | ❌ Data sent to OpenAI |
| Offline | ❌ Always online |

**With 100 daily queries:**
- **Ollama**: ~$60/year (electricity) ✅
- **OpenAI**: ~$700-3000/year ❌

**Savings: $640-2940/year!**

## Performance Characteristics

### Speed (First query, small docs)
- **Ollama (CPU)**: 2-10 seconds
- **Ollama (GPU)**: 0.5-2 seconds
- **OpenAI**: 1-3 seconds (network latency)

### Quality (Subjective)
- **llama2/zephyr**: 95% of GPT-3.5-turbo quality ✅
- **GPT-4**: Slightly better but 10x cost
- **GPT-3.5**: Strong baseline

### Hardware Requirements

| Aspect | Min | Recommended | Optimal |
|--------|-----|-------------|---------|
| CPU | 2 cores | 4 cores | 8+ |
| RAM | 4 GB | 8 GB | 16+ GB |
| Storage | 8 GB | 20 GB | 50+ GB |
| GPU | None | 4GB | 8GB+ VRAM |

**Works on:** Any laptop from last 5 years!

## Configuration

See [OLLAMA_SETUP.md](OLLAMA_SETUP.md) for detailed Ollama setup and configuration.

### Environment Variables (Optional)

Create `.env` file:

```
# Ollama settings
OLLAMA_MODEL=llama2
OLLAMA_HOST=http://localhost:11434

# Or use OpenAI (optional)
OPENAI_API_KEY=sk-xxx
OPENAI_MODEL=gpt-3.5-turbo
```

## Supported File Formats

- **PDF** (.pdf)
- **Markdown** (.md)
- **Text** (.txt)

## Troubleshooting

### "Cannot connect to Ollama"
```bash
# Make sure Ollama is running
ollama serve

# Or check if it's running:
curl http://localhost:11434/api/tags
```

### "Model not found"
```bash
# Download the model
ollama pull llama2

# Verify
ollama list
```

### Slow Performance
1. Use faster model: `ollama pull mistral`
2. Enable GPU acceleration (if available)
3. Reduce `chunk_size` for faster processing

### Out of Memory
1. Use smaller model: `ollama pull orca-mini`
2. Reduce chunk_size
3. Add more RAM or use GPU

See [OLLAMA_SETUP.md](OLLAMA_SETUP.md) for more detailed troubleshooting.

## Examples

See [examples.py](examples.py) for 6 working code examples including:
- Basic usage
- Advanced queries
- Save/load vector stores
- Custom parameters
- Batch processing
- Source analysis

```bash
python examples.py
```

## Advanced Features

### Custom Embeddings

```python
from langchain_community.embeddings import HuggingFaceEmbeddings

rag = RAGSystem(
    embeddings_model="all-mpnet-base-v2"  # Larger, higher quality
)
```

### Different Vector Stores

```python
# Use Chroma instead of FAISS
from langchain_community.vectorstores import Chroma

vectors = Chroma.from_documents(chunks, embeddings)
```

### Parallel Document Processing

Modify `load_documents_from_directory()` for concurrent loading.

### Stream Query Results

```python
# For real-time response streaming
from langchain.callbacks.streaming_stdout import StreamingStdOutCallbackHandler

rag.llm.callbacks = [StreamingStdOutCallbackHandler()]
```

## Deployment

### Docker

```dockerfile
FROM python:3.10
WORKDIR /app
COPY . .
RUN pip install -e .
CMD ["python", "main.py"]
```

### Cloud

- **AWS EC2** + Ollama on GPU instance
- **HuggingFace Spaces** - Free tier
- **Modal** - Serverless GPUs

## Contributing

Contributions welcome! Areas for improvement:
- Additional document loaders (DOCX, PPT, etc.)
- More vector store options
- Web UI
- API server
- Performance optimizations

## License

MIT - Use freely for any purpose

## Support

- 📖 [OLLAMA_SETUP.md](OLLAMA_SETUP.md) - Ollama setup guide
- 📖 [SETUP.md](SETUP.md) - General setup guide
- 📖 [QUICK_REFERENCE.md](QUICK_REFERENCE.md) - Code snippets
- 🐛 [issues](https://github.com) - Report issues
- 💬 [Ollama Discord](https://discord.gg/ollama) - Community help

## Related Projects

- **Ollama**: https://ollama.ai
- **LangChain**: https://python.langchain.com
- **FAISS**: https://github.com/facebookresearch/faiss
- **HuggingFace**: https://huggingface.co

---

**Made for local, private, cost-effective AI** 🎉  
**Get started now**: Download [Ollama](https://ollama.ai), then `pip install -e .` and `python main.py`

**Version**: 0.1.0  
**Last Updated**: March 1, 2026


## Project Structure

```
RAG_LLM/
├── main.py                      # Main RAG system implementation
├── pyproject.toml              # Project dependencies
├── .env.example                # Environment variables template
├── README.md                   # This file
├── OVERVIEW_RAI.md            # Sample document (Robotics & AI overview)
└── Program Specific Outcomes.md # Sample document (Program outcomes)
```

## Installation

### 1. Set up Python Environment

```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
# On Windows:
.venv\Scripts\activate

# On macOS/Linux:
source .venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -e .
```

Or install packages directly:

```bash
pip install langchain langchain-openai langchain-community pypdf python-dotenv faiss-cpu
```

### 3. Configure OpenAI API

1. Get your OpenAI API key from [OpenAI Platform](https://platform.openai.com/api-keys)

2. Create a `.env` file in the project root:

```bash
cp .env.example .env
```

3. Add your API key to `.env`:

```
OPENAI_API_KEY=your_api_key_here
```

## Usage

### Basic Usage

```python
from main import RAGSystem

# Initialize the RAG system
rag = RAGSystem(model_name="gpt-3.5-turbo")

# Load documents from directory
rag.load_documents_from_directory("./")

# Process documents (create embeddings and vector store)
rag.process_documents()

# Query the system
result = rag.query("What is the program about?")
print(result["answer"])

# View source documents
for doc in result["source_documents"]:
    print(f"Source: {doc['source']}")
    print(f"Content: {doc['content']}")
```

### Command Line Usage

Run the example queries:

```bash
python main.py
```

This will:
1. Load all PDF and MD files from the current directory
2. Create embeddings and a vector store
3. Run example queries and display results
4. Save the vector store for later use

### Advanced Usage

#### Save and Load Vector Store

```python
from main import RAGSystem

# Create and process documents
rag = RAGSystem()
rag.load_documents_from_directory("./documents")
rag.process_documents()

# Save for later use
rag.save_vector_store("./vector_store")

# Later, load the saved vector store
rag2 = RAGSystem()
rag2.load_vector_store("./vector_store")

# Query without reprocessing
result = rag2.query("Your question here")
```

#### Customize Models and Parameters

```python
rag = RAGSystem(
    model_name="gpt-4",  # Use GPT-4 instead
    chunk_size=500,  # Smaller chunks
    chunk_overlap=100,
    embeddings_model="text-embedding-3-large"  # Larger embeddings
)
```

## Configuration

### Environment Variables

See `.env.example` for all available variables:

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENAI_API_KEY` | Your OpenAI API key | Required |

### RAGSystem Parameters

```python
RAGSystem(
    model_name="gpt-3.5-turbo",      # LLM model to use
    chunk_size=1000,                 # Size of text chunks
    chunk_overlap=200,               # Overlap between chunks
    embeddings_model="text-embedding-3-small"  # Embedding model
)
```

## Supported File Formats

- **PDF Files** (.pdf) - Extracted using PyPDF
- **Markdown Files** (.md) - Loaded as plain text
- **Text Files** (.txt) - Loaded as plain text

## RAGSystem API

### Main Methods

#### `load_documents_from_directory(directory_path: str) -> List`
Load all PDF and Markdown files from a directory.

#### `process_documents()`
Process loaded documents by chunking and creating embeddings.

#### `query(question: str) -> dict`
Query the RAG system and get answers with source attribution.

Returns:
```python
{
    "question": "Your question",
    "answer": "The answer from LLM",
    "source_documents": [
        {
            "content": "Document text",
            "source": "file.pdf",
            "page": 1
        }
    ]
}
```

#### `save_vector_store(path: str)`
Save the vector store to disk.

#### `load_vector_store(path: str) -> bool`
Load a previously saved vector store.

## How It Works

```
┌─────────────────────────┐
│   Input Documents       │
│  (PDF, MD, TXT files)   │
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐
│  Document Loading       │
│  (PyPDFLoader, etc.)    │
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐
│  Text Chunking          │
│  (RecursiveCharSplit)   │
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐
│  Create Embeddings      │
│  (OpenAI Embeddings)    │
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐
│  Vector Store           │
│  (FAISS)                │
└────────────┬────────────┘
             │
      ┌──────┴──────┐
      │   Save      │
      | (Optional)  |
      └──────┬──────┘
             │
             ▼
┌─────────────────────────┐
│  Query Processing       │
│  (RetrievalQA)          │
└────────────┬────────────┘
             │
      ┌──────┴──────┐
      │             │
      ▼             ▼
   Retrieval     LLM
   (FAISS)      (GPT-3.5/4)
      │             │
      └──────┬──────┘
             │
             ▼
┌─────────────────────────┐
│  Response + Sources     │
│  Attributed Answers     │
└─────────────────────────┘
```

## Costs and Models

### OpenAI API Costs

| Model | Use | Cost |
|-------|-----|------|
| gpt-3.5-turbo | Query generation | ~$0.002/1K tokens |
| gpt-4 | Higher quality (5-10x) | ~$0.03/1K tokens |
| text-embedding-3-small | Embeddings | $0.02/1M tokens |
| text-embedding-3-large | Better embeddings | $0.13/1M tokens |

### Optimize Costs

- Use smaller models for prototyping
- Batch queries when possible
- Save vector stores to avoid re-embedding
- Use `chunk_overlap` strategically

## Troubleshooting

### "OPENAI_API_KEY not set"
- Create `.env` file with your API key: `OPENAI_API_KEY=sk-xxx`
- Or set environment variable: `export OPENAI_API_KEY=sk-xxx`

### "No documents loaded"
- Ensure PDF/MD files are in the directory
- Check file permissions
- Verify file formats are supported

### "Vector store not initialized"
- Call `process_documents()` before `query()`
- Or call `load_vector_store(path)` with existing store

### Slow performance
- Reduce `chunk_size` for faster processing
- Use smaller embedding model
- Use `gpt-3.5-turbo` instead of `gpt-4`

## Advanced Features

### Custom Document Sources

Extend the loader to support more formats (DOCX, PPT, etc.):

```python
from langchain_community.document_loaders import UnstructuredFileLoader

# Add to load_documents_from_directory()
loader = UnstructuredFileLoader(file_path)
docs = loader.load()
```

### Generate with Different Prompts

```python
# Modify chain type for different behaviors
self.qa_chain = RetrievalQA.from_chain_type(
    llm=self.llm,
    chain_type="map_reduce",  # or "refine"
    retriever=self.vector_store.as_retriever()
)
```

### Use Different Vector Stores

```python
from langchain_community.vectorstores import Chroma, Pinecone

# Use Chroma instead of FAISS
self.vector_store = Chroma.from_documents(chunks, self.embeddings)
```

## Performance Tips

1. **Chunking Strategy**: Larger chunks for coherent topics, smaller for diversity
2. **Embedding Model**: Use `text-embedding-3-large` for complex domains
3. **Retrieval**: Adjust `search_kwargs={"k": 4}` for number of sources
4. **LLM Temperature**: Lower (0.3) for factual answers, higher (0.9) for creative

## License

This project is provided as-is for educational and commercial use.

## Contributing

Contributions are welcome! Please follow standard Python conventions and add tests for new features.

## Support

For issues, questions, or suggestions:
1. Check the Troubleshooting section
2. Review OpenAI's documentation
3. Check LangChain's documentation

---

**Last Updated**: March 1, 2026  
**Version**: 0.1.0
