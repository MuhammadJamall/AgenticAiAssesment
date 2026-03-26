# AI Support Triage Assistant

An intelligent support ticketing system that uses RAG (Retrieval-Augmented Generation) and structured data lookup to route and prioritize support requests.

## Features

- **Query Routing**: Automatically classifies queries into 5 categories (KNOWLEDGE_BASE, TICKET_LOOKUP, ACCOUNT_LOOKUP, AMBIGUOUS, UNSUPPORTED)
- **Knowledge Base Retrieval**: Uses FAISS + HuggingFace embeddings for semantic search over documentation
- **Structured Data Queries**: Searches across tickets.json and accounts.json
- **Priority Triage**: Ranks open tickets by priority, customer health, and account tier
- **Explicit Refusal**: Prevents hallucination by refusing unsupported questions
- **Structured Output**: Every response includes routing decision, confidence, sources, and reasoning

## Quick Start

### Prerequisites

- Python 3.9+
- pip / virtualenv
- Groq API key (free at https://console.groq.com)

### Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd ai-support-triage

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Download embedding model (runs on first startup)
python -c "from langchain_huggingface import HuggingFaceEmbeddings; HuggingFaceEmbeddings(model_name='all-MiniLM-L6-v2')"