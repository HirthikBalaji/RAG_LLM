"""
RAG LLM Examples
This file contains practical examples of using the RAG system.
"""

from main import RAGSystem
import os


def example_1_basic_usage():
    """
    Example 1: Basic usage - Load documents and query
    """
    print("\n" + "="*80)
    print("EXAMPLE 1: Basic Usage")
    print("="*80 + "\n")

    # Initialize RAG system
    rag = RAGSystem(model_name="gpt-3.5-turbo")

    # Load documents from current directory
    print("Loading documents...")
    rag.load_documents_from_directory(".")

    # Process documents
    print("Processing documents (creating embeddings)...")
    if not rag.process_documents():
        print("Failed to process documents")
        return

    # Ask a simple question
    query = "What is the Robotics and AI program?"
    print(f"\nQuery: {query}")
    print("-" * 80)

    result = rag.query(query)

    if "error" not in result:
        print(f"Answer:\n{result['answer']}\n")
        print("Source Documents:")
        for doc in result["source_documents"]:
            print(f"  - From: {doc['source']}")
    else:
        print(f"Error: {result['error']}")


def example_2_advanced_queries():
    """
    Example 2: Multiple advanced queries with source tracking
    """
    print("\n" + "="*80)
    print("EXAMPLE 2: Advanced Queries with Source Tracking")
    print("="*80 + "\n")

    rag = RAGSystem(model_name="gpt-3.5-turbo", chunk_size=1000)

    print("Loading and processing documents...")
    rag.load_documents_from_directory(".")
    rag.process_documents()

    queries = [
        "List the Program Specific Outcomes",
        "What are the key technologies in the program?",
        "What industries need skilled professionals in Robotics and AI?",
    ]

    for query in queries:
        print(f"\n{'='*80}")
        print(f"Q: {query}")
        print("-" * 80)

        result = rag.query(query)

        if "error" not in result:
            print(f"A: {result['answer']}\n")

            print("Supporting Evidence:")
            for i, doc in enumerate(result["source_documents"][:2], 1):
                print(f"  [{i}] {doc['source']}: {doc['content'][:150]}...")
        else:
            print(f"Error: {result['error']}")


def example_3_save_and_load_vector_store():
    """
    Example 3: Persistent vector stores - Save once, use many times
    """
    print("\n" + "="*80)
    print("EXAMPLE 3: Save and Load Vector Store (Persistent Storage)")
    print("="*80 + "\n")

    vector_store_path = "./vector_store_example"

    # Check if we need to create the vector store
    if not os.path.exists(vector_store_path):
        print("Creating vector store for the first time...")
        rag = RAGSystem(model_name="gpt-3.5-turbo")
        rag.load_documents_from_directory(".")
        rag.process_documents()

        # Save for reuse
        print(f"Saving vector store to {vector_store_path}")
        rag.save_vector_store(vector_store_path)
        print("Vector store saved!")
    else:
        print(f"Vector store already exists at {vector_store_path}")

    # Load the saved vector store
    print("\nLoading vector store from disk...")
    rag = RAGSystem(model_name="gpt-3.5-turbo")
    rag.load_vector_store(vector_store_path)
    print("Vector store loaded successfully!")

    # Use it for queries (no reprocessing needed)
    query = "What skills will students learn?"
    print(f"\nQuery: {query}")
    result = rag.query(query)

    if "error" not in result:
        print(f"Answer: {result['answer']}")
    else:
        print(f"Error: {result['error']}")


def example_4_custom_parameters():
    """
    Example 4: Custom parameters for different use cases
    """
    print("\n" + "="*80)
    print("EXAMPLE 4: Custom Parameters")
    print("="*80 + "\n")

    # For high-quality responses (slower, more expensive)
    print("\nSetup #1: High Quality (GPT-4 + Large Embeddings)")
    print("-" * 80)
    rag_quality = RAGSystem(
        model_name="gpt-4",
        chunk_size=1000,
        chunk_overlap=200,
        embeddings_model="text-embedding-3-large"
    )
    print("✓ Configured for high-quality responses")
    print("  Model: GPT-4")
    print("  Embeddings: text-embedding-3-large")
    print("  Cost: High | Speed: Slow | Quality: Excellent")

    # For fast, budget-friendly responses
    print("\nSetup #2: Fast & Budget (GPT-3.5 + Small Embeddings)")
    print("-" * 80)
    rag_fast = RAGSystem(
        model_name="gpt-3.5-turbo",
        chunk_size=1500,  # Larger chunks = less API calls
        chunk_overlap=300,
        embeddings_model="text-embedding-3-small"
    )
    print("✓ Configured for fast, budget-friendly responses")
    print("  Model: GPT-3.5-turbo")
    print("  Embeddings: text-embedding-3-small")
    print("  Cost: Low | Speed: Fast | Quality: Good")

    # For specialized context (smaller chunks)
    print("\nSetup #3: Specialized (Smaller chunks, more context)")
    print("-" * 80)
    rag_specialized = RAGSystem(
        model_name="gpt-3.5-turbo",
        chunk_size=500,
        chunk_overlap=100,
    )
    print("✓ Configured for specialized/detailed responses")
    print("  Chunk Size: 500 (smaller)")
    print("  Best for: Detailed, specific information")


def example_5_batch_processing():
    """
    Example 5: Process multiple questions efficiently
    """
    print("\n" + "="*80)
    print("EXAMPLE 5: Batch Query Processing")
    print("="*80 + "\n")

    # Initialize once
    rag = RAGSystem(model_name="gpt-3.5-turbo")
    rag.load_documents_from_directory(".")
    rag.process_documents()

    # Process multiple queries
    questions = [
        "What is the focus of the R&AI program?",
        "What are PSO1, PSO2, and PSO3?",
        "What industries value this program?",
    ]

    results = []
    for i, question in enumerate(questions, 1):
        print(f"\n[{i}/{len(questions)}] Processing: {question}")
        result = rag.query(question)
        results.append(result)

        if "error" not in result:
            print(f"    ✓ Got answer ({len(result['answer'])} characters)")
        else:
            print(f"    ✗ Error: {result['error']}")

    # Generate summary report
    print("\n" + "="*80)
    print("BATCH PROCESSING SUMMARY")
    print("="*80)
    print(f"Total questions processed: {len(results)}")
    print(f"Successful responses: {sum(1 for r in results if 'error' not in r)}")
    print(f"Failed responses: {sum(1 for r in results if 'error' in r)}")


def example_6_source_analysis():
    """
    Example 6: Deep dive into source documents
    """
    print("\n" + "="*80)
    print("EXAMPLE 6: Source Document Analysis")
    print("="*80 + "\n")

    rag = RAGSystem(model_name="gpt-3.5-turbo")
    rag.load_documents_from_directory(".")
    rag.process_documents()

    query = "What are the key technologies?"
    print(f"Query: {query}\n")

    result = rag.query(query)

    if "error" not in result:
        print("RESPONSE:")
        print("-" * 80)
        print(result["answer"])

        print("\n" + "="*80)
        print("SOURCE DOCUMENTS ANALYSIS:")
        print("="*80)

        for i, doc in enumerate(result["source_documents"], 1):
            print(f"\nSource [{i}]:")
            print(f"  File: {doc['source']}")
            print(f"  Page: {doc['page']}")
            print(f"  Relevance: Content specifically addresses the query")
            print(f"  Excerpt (first 200 chars):")
            print(f"  {doc['content'][:200]}...")


def main():
    """
    Run all examples
    """
    print("\n" + "="*80)
    print("RAG LLM SYSTEM - USAGE EXAMPLES")
    print("="*80)

    try:
        # Check API key
        if not os.getenv("OPENAI_API_KEY"):
            print("\n⚠️  WARNING: OPENAI_API_KEY not set!")
            print("Please create .env file with: OPENAI_API_KEY=sk-your-key-here")
            return

        # Run examples
        example_1_basic_usage()
        # example_2_advanced_queries()  # Uncomment to run
        # example_3_save_and_load_vector_store()  # Uncomment to run
        example_4_custom_parameters()
        # example_5_batch_processing()  # Uncomment to run
        # example_6_source_analysis()  # Uncomment to run

        print("\n" + "="*80)
        print("✓ Examples completed successfully!")
        print("="*80 + "\n")

    except Exception as e:
        print(f"\n✗ Error running examples: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
