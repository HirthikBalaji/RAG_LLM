"""
RAG LLM System for PDF and Markdown Files with Local AI Models (Ollama)

This module implements a Retrieval-Augmented Generation (RAG) system
that processes PDF and Markdown documents and queries them using local LLMs (Ollama)
without requiring API keys or internet connections after setup.

Supported Models:
- qwen3:8b (7B/13B) - General purpose, great default
- mistral (7B) - Fastest, good quality
- neural-chat (7B) - Optimized for chat
- orca-mini (3B) - Smallest, mobile-friendly
- zephyr (7B) - Instruction-tuned, very capable
"""

import os
import glob
from pathlib import Path
from typing import Optional, List, Dict
import logging
import requests

from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()


class RAGSystem:
    """
    A Retrieval-Augmented Generation system using local AI models (Ollama)
    for processing and querying PDF and Markdown files.
    """

    def __init__(
        self,
        model_name: str = "qwen3:8b",
        chunk_size: int = 1000,
        chunk_overlap: int = 200,
        embeddings_model: str = "all-MiniLM-L6-v2",
        ollama_host: str = "http://localhost:11434",
        use_openai: bool = False
    ):
        """
        Initialize the RAG system with local models (Ollama).

        Args:
            model_name: Name of the Ollama model (qwen3:8b, mistral, zephyr, etc.)
            chunk_size: Size of text chunks for document splitting
            chunk_overlap: Overlap between chunks for context preservation
            embeddings_model: HuggingFace embedding model name
            ollama_host: URL to Ollama service
            use_openai: If True, use OpenAI (requires OPENAI_API_KEY). If False, use Ollama (local)
        """
        self.model_name = model_name
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.embeddings_model = embeddings_model
        self.ollama_host = ollama_host
        self.use_openai = use_openai

        # Initialize embeddings (always local with HuggingFace)
        logger.info(f"Initializing embeddings: {embeddings_model}")
        try:
            self.embeddings = HuggingFaceEmbeddings(
                model_name=embeddings_model,
                model_kwargs={'device': 'cpu'},  # Use 'cuda' for GPU
                encode_kwargs={'normalize_embeddings': True}
            )
            logger.info(f"✓ Embeddings initialized: {embeddings_model}")
        except Exception as e:
            logger.error(f"Error initializing embeddings: {e}")
            raise

        # Initialize LLM
        if use_openai:
            logger.info("Using OpenAI API for LLM")
            try:
                from langchain_openai import ChatOpenAI
                self.llm = ChatOpenAI(model_name=model_name, temperature=0.7)
            except Exception as e:
                logger.error(f"Error initializing OpenAI: {e}")
                raise
        else:
            logger.info(f"Using Ollama (local) for LLM: {model_name}")
            logger.info(f"Ollama server: {ollama_host}")
            
            # Check if Ollama is running
            if not self._check_ollama_connection():
                raise ConnectionError(
                    f"Cannot connect to Ollama at {ollama_host}\n"
                    "Please install and start Ollama:\n"
                    "  1. Download: https://ollama.ai\n"
                    "  2. Install and run: ollama serve\n"
                    "  3. Pull model: ollama pull qwen3:8b\n"
                    "Then restart this script."
                )
            
            # Check if model is available
            if not self._check_model_available(model_name):
                logger.warning(f"Model '{model_name}' not found locally")
                self._pull_model_interactive(model_name)
            
            try:
                self.llm = Ollama(
                    model=model_name,
                    base_url=ollama_host,
                    temperature=0.7
                )
                logger.info(f"✓ Ollama LLM initialized: {model_name}")
            except Exception as e:
                logger.error(f"Error initializing Ollama: {e}")
                raise

        # Text splitter for chunking documents
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=["\n\n", "\n", " ", ""]
        )

        self.vector_store = None
        self.qa_chain = None
        self.retriever = None
        self.documents = []

        logger.info(f"✓ RAG System initialized successfully")

    def _check_ollama_connection(self) -> bool:
        """Check if Ollama server is running and can be reached."""
        try:
            response = requests.get(f"{self.ollama_host}/api/tags", timeout=3)
            return response.status_code == 200
        except Exception as e:
            logger.error(f"Ollama connection failed: {e}")
            return False

    def _check_model_available(self, model_name: str) -> bool:
        """Check if a model is downloaded and available in Ollama."""
        try:
            response = requests.get(f"{self.ollama_host}/api/tags", timeout=5)
            if response.status_code == 200:
                models = response.json().get("models", [])
                available_models = [m["name"].split(":")[0] for m in models]
                return model_name in available_models
        except Exception as e:
            logger.warning(f"Could not check available models: {e}")
        return False

    def _pull_model_interactive(self, model_name: str):
        """Interactively pull a model from Ollama."""
        print(f"\n⚠️  Model '{model_name}' not found locally")
        print(f"Available models: qwen3:8b, mistral, neural-chat, zephyr, orca-mini")
        choice = input(f"\nDo you want to download '{model_name}'? (y/n): ")
        
        if choice.lower() == 'y':
            logger.info(f"Pulling model '{model_name}' - this may take a few minutes...")
            try:
                requests.post(f"{self.ollama_host}/api/pull", json={"name": model_name}, timeout=300)
                logger.info(f"✓ Model '{model_name}' downloaded successfully")
            except Exception as e:
                raise RuntimeError(f"Failed to pull model: {e}")
        else:
            raise RuntimeError(f"Model '{model_name}' not available")

    @staticmethod
    def list_available_models(ollama_host: str = "http://localhost:11434") -> List[Dict]:
        """
        List all available local models in Ollama.

        Args:
            ollama_host: URL to Ollama service

        Returns:
            List of available models with metadata
        """
        try:
            response = requests.get(f"{ollama_host}/api/tags", timeout=5)
            if response.status_code == 200:
                return response.json().get("models", [])
        except Exception as e:
            logger.error(f"Error fetching models: {e}")
        return []

    def load_documents_from_directory(self, directory_path: str) -> List:
        """
        Load PDF and Markdown files from a directory.

        Args:
            directory_path: Path to the directory containing documents

        Returns:
            List of loaded documents
        """
        documents = []
        directory = Path(directory_path)

        if not directory.exists():
            logger.error(f"Directory not found: {directory_path}")
            return documents

        # Load PDF files
        pdf_files = glob.glob(os.path.join(directory_path, "*.pdf"))
        for pdf_file in pdf_files:
            try:
                logger.info(f"Loading PDF: {pdf_file}")
                loader = PyPDFLoader(pdf_file)
                docs = loader.load()
                documents.extend(docs)
                logger.info(f"  ✓ Loaded {len(docs)} pages from {os.path.basename(pdf_file)}")
            except Exception as e:
                logger.error(f"  ✗ Error loading PDF {pdf_file}: {e}")

        # Load Markdown files
        md_files = glob.glob(os.path.join(directory_path, "*.md"))
        for md_file in md_files:
            try:
                logger.info(f"Loading Markdown: {md_file}")
                loader = TextLoader(md_file, encoding='utf-8')
                docs = loader.load()
                documents.extend(docs)
                logger.info(f"  ✓ Loaded {os.path.basename(md_file)}")
            except Exception as e:
                logger.error(f"  ✗ Error loading Markdown {md_file}: {e}")

        self.documents = documents
        logger.info(f"✓ Total documents loaded: {len(documents)}")
        return documents

    def process_documents(self):
        """
        Process loaded documents by chunking and creating embeddings.
        This creates or updates the vector store.
        """
        if not self.documents:
            logger.warning("No documents loaded. Please load documents first.")
            return False

        try:
            # Split documents into chunks
            logger.info("Splitting documents into chunks...")
            chunks = self.text_splitter.split_documents(self.documents)
            logger.info(f"  ✓ Created {len(chunks)} chunks")

            # Create vector store with local embeddings
            logger.info("Creating vector store with FAISS...")
            self.vector_store = FAISS.from_documents(
                chunks,
                self.embeddings
            )
            logger.info("  ✓ Vector store created successfully")

            # Store retriever for query method
            self.retriever = self.vector_store.as_retriever(search_kwargs={"k": 4})
            logger.info("  ✓ Retriever configured successfully")
            return True

        except Exception as e:
            logger.error(f"Error processing documents: {e}")
            import traceback
            traceback.print_exc()
            return False

    def query(self, question: str) -> dict:
        """
        Query the RAG system with a question using local LLM.

        Args:
            question: The question to ask about the documents

        Returns:
            Dictionary containing answer and source documents
        """
        if not hasattr(self, 'retriever') or not self.retriever:
            logger.error("Retriever not initialized. Process documents first.")
            return {"error": "Retriever not initialized"}

        try:
            logger.info(f"Processing query: {question}")
            
            # Retrieve relevant documents
            retrieved_docs = self.retriever.invoke(question)
            
            # Prepare context from retrieved documents
            context_text = "\n\n".join([
                f"Document: {doc.metadata.get('source', 'Unknown')}\n{doc.page_content}"
                for doc in retrieved_docs
            ])
            
            # Create prompt for the LLM
            prompt_text = f"""Use the following context to answer the question. 
If you don't know the answer, just say that you don't know.

Context:
{context_text}

Question: {question}

Answer:"""
            
            # Generate answer using the LLM
            answer = self.llm.invoke(prompt_text)
            
            # Format output
            response = {
                "question": question,
                "answer": answer,
                "source_documents": [
                    {
                        "content": doc.page_content[:200] if len(doc.page_content) > 200 else doc.page_content,
                        "source": doc.metadata.get("source", "Unknown"),
                        "page": doc.metadata.get("page", "N/A")
                    }
                    for doc in retrieved_docs
                ]
            }

            logger.info("✓ Query processed successfully")
            return response

        except Exception as e:
            logger.error(f"Error processing query: {e}")
            import traceback
            traceback.print_exc()
            return {"error": str(e)}

    def save_vector_store(self, path: str):
        """
        Save the vector store to disk for later use.

        Args:
            path: Path where to save the vector store
        """
        if not self.vector_store:
            logger.warning("No vector store to save")
            return False

        try:
            self.vector_store.save_local(path)
            logger.info(f"✓ Vector store saved to {path}")
            return True
        except Exception as e:
            logger.error(f"Error saving vector store: {e}")
            return False

    def load_vector_store(self, path: str) -> bool:
        """
        Load a previously saved vector store from disk.

        Args:
            path: Path to the saved vector store

        Returns:
            True if successful, False otherwise
        """
        try:
            self.vector_store = FAISS.load_local(path, self.embeddings)

            # Setup retriever with loaded vector store
            self.retriever = self.vector_store.as_retriever(search_kwargs={"k": 4})

            logger.info(f"✓ Vector store loaded from {path}")
            return True
        except Exception as e:
            logger.error(f"Error loading vector store: {e}")
            import traceback
            traceback.print_exc()
            return False


def show_available_models(ollama_host: str = "http://localhost:11434"):
    """Display available Ollama models."""
    print("\n" + "="*80)
    print("AVAILABLE OLLAMA MODELS")
    print("="*80 + "\n")

    models = RAGSystem.list_available_models(ollama_host)

    if models:
        for model in models:
            print(f"  • {model['name']}")
    else:
        print("  No models found locally.")
        print("\n  To download a model, run:")
        print("    ollama pull qwen3:8b          # 7B, recommended for most use cases")
        print("    ollama pull mistral         # 7B, very fast")
        print("    ollama pull zephyr          # 7B, instruction-tuned")
        print("    ollama pull orca-mini       # 3B, lightweight")


def main():
    """
    Main function demonstrating RAG system with local AI models (Ollama).
    """
    print("\n" + "="*80)
    print("RAG LLM SYSTEM - LOCAL AI MODELS (OLLAMA)")
    print("="*80 + "\n")

    # Check if Ollama is available
    logger.info("Checking Ollama availability...")
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=3)
        ollama_available = response.status_code == 200
    except:
        ollama_available = False
    
    if not ollama_available:
        print("\n⚠️  Ollama not running!")
        print("\nTo run Ollama locally:")
        print("  1. Download from: https://ollama.ai")
        print("  2. Install and run: ollama serve")
        print("  3. In another terminal: ollama pull qwen3:8b")
        print("  4. Run this script again")
        return

    # Show available models
    show_available_models()

    # Initialize RAG system with local model
    try:
        rag_system = RAGSystem(
            model_name="qwen3:8b",  # Local Ollama model (or mistral, zephyr, orca-mini)
            chunk_size=1000,
            chunk_overlap=200,
            embeddings_model="all-MiniLM-L6-v2"  # Valid HuggingFace embedding model
        )
    except Exception as e:
        logger.error(f"Failed to initialize RAG system: {e}")
        return

    # Load documents from current directory
    docs_directory = os.path.dirname(os.path.abspath(__file__))
    logger.info(f"Loading documents from: {docs_directory}")

    documents = rag_system.load_documents_from_directory(docs_directory)

    if not documents:
        logger.warning("No documents loaded. Please add PDF or Markdown files.")
        return

    # Process documents
    if not rag_system.process_documents():
        logger.error("Failed to process documents")
        return

    # Save vector store
    vector_store_path = os.path.join(docs_directory, "vector_store")
    rag_system.save_vector_store(vector_store_path)

    # Example queries
    example_queries = [
        "What is the Robotics and AI program about?",
        "What are the Program Specific Outcomes?",
        "What skills will students learn?",
    ]

    print("\n" + "="*80)
    print("RAG LLM SYSTEM - QUERY RESULTS (Using Local Ollama)")
    print("="*80 + "\n")

    for query in example_queries:
        print(f"\nQuestion: {query}")
        print("-" * 80)

        result = rag_system.query(query)

        if "error" in result:
            print(f"Error: {result['error']}")
        else:
            print(f"Answer: {result['answer']}")
            print("\nSource Documents:")
            for i, doc in enumerate(result["source_documents"], 1):
                print(f"  [{i}] Source: {doc['source']} (Page: {doc['page']})")
                print(f"      Content: {doc['content'][:100]}...")
        print()


if __name__ == "__main__":
    main()
