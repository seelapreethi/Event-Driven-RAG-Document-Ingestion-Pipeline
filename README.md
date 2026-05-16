# Event-Driven RAG Ingestion Pipeline

A scalable, event-driven Retrieval Augmented Generation (RAG) ingestion pipeline built using Python, RabbitMQ, ChromaDB, FastAPI, Sentence Transformers, and Docker.

This project demonstrates how modern AI systems continuously ingest, process, embed, and index documents into a vector database for semantic retrieval. The architecture is asynchronous and production-oriented, making it suitable for scalable enterprise AI applications.


# Overview

Large Language Models (LLMs) struggle with real-time and domain-specific knowledge updates because retraining models frequently is expensive and impractical.

Retrieval Augmented Generation (RAG) solves this problem by retrieving relevant external information during inference time.

This project focuses on the ingestion side of a RAG system:

- Detecting new documents
- Publishing ingestion events
- Consuming events asynchronously
- Generating embeddings
- Storing vectors in a vector database
- Providing semantic retrieval APIs

The system follows an event-driven microservice architecture for scalability, resilience, and maintainability.



# Tech Stack

## Backend & APIs
- Python
- FastAPI
- Uvicorn

## Messaging Queue
- RabbitMQ

## Vector Database
- ChromaDB

## Embedding Model
- Sentence Transformers
- all-MiniLM-L6-v2

## Containerization
- Docker
- Docker Compose

## Testing
- Pytest
- Requests



# Architecture Diagram


                ┌────────────────────┐
                │ raw_documents/     │
                │ txt / md files     │
                └─────────┬──────────┘
                          │
                          ▼
                ┌────────────────────┐
                │ Producer Service   │
                │ Watches directory  │
                └─────────┬──────────┘
                          │
                    Publish Message
                          │
                          ▼
                ┌────────────────────┐
                │ RabbitMQ Queue     │
                │ document_queue     │
                └─────────┬──────────┘
                          │
                    Consume Message
                          │
                          ▼
                ┌────────────────────┐
                │ Consumer Service   │
                │ Generate Embedding │
                │ Store in ChromaDB  │
                └─────────┬──────────┘
                          │
                          ▼
                ┌────────────────────┐
                │ Retrieval API      │
                │ FastAPI            │
                └────────────────────┘


# Features

- Event-driven architecture
- Asynchronous document ingestion
- Semantic vector search
- FastAPI retrieval endpoint
- Dockerized services
- Scalable microservice design
- Idempotent ingestion handling
- Persistent vector storage
- Real-time document indexing



# Project Structure


event-driven-rag-pipeline/
│
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── README.md
├── .gitignore
│
├── data/
│   └── raw_documents/
│       ├── doc1.txt
│       ├── doc2.txt
│       └── ...
│
├── logs/
│
├── producer_service/
│   ├── Dockerfile
│   ├── app/
│   │   ├── main.py
│   │   └── utils.py
│   │
│   └── tests/
│       └── test_producer.py
│
├── consumer_service/
│   ├── Dockerfile
│   ├── app/
│   │   ├── main.py
│   │   ├── embedding_model.py
│   │   ├── vector_db_client.py
│   │   ├── retrieval_api.py
│   │   └── utils.py
│   │
│   └── tests/
│       └── test_consumer.py
│
└── tests/
    └── integration_test.py



# Setup & Installation

## 1. Clone Repository

git clone https://github.com/your-username/event-driven-rag-pipeline.git

cd event-driven-rag-pipeline


## 2. Configure Environment Variables

Copy:

cp .env.example .env


Modify values if needed.



## 3. Build and Start Services

docker-compose up --build


This starts:

- RabbitMQ
- ChromaDB
- Producer Service
- Consumer Service
- FastAPI Retrieval API


# Service URLs

## RabbitMQ Dashboard

http://localhost:15672


Credentials:

Username: guest
Password: guest


## FastAPI Swagger Docs

http://localhost:8080/docs




# Usage Instructions

# Adding Documents

Add new `.txt` or `.md` files into:

data/raw_documents/

Example:

data/raw_documents/new_doc.txt

Example content:

Vector databases are optimized for semantic similarity search.


The producer service automatically detects the file and publishes it to RabbitMQ.

The consumer service:
- Consumes the message
- Generates embeddings
- Stores vectors in ChromaDB



# Retrieval API

## Endpoint

POST /search


## Example CURL Request

curl -X POST http://localhost:8080/search \
-H "Content-Type: application/json" \
-d '{
  "query_text": "machine learning",
  "top_k": 3
}'


## Example Response

[
  {
    "document_id": "doc2",
    "content": "Machine learning models improve performance by learning patterns from historical datasets.",
    "distance": 0.24
  }
]


# Testing Instructions

## Run Unit Tests

pytest


## Run Integration Test

python tests/integration_test.py


# Key Design Decisions

# Why RabbitMQ?

RabbitMQ was selected because:

- Lightweight and easy to configure
- Reliable asynchronous messaging
- Supports durable queues
- Excellent for event-driven microservices

It decouples producer and consumer services, allowing independent scaling.


# Why ChromaDB?

ChromaDB was chosen because:

- Purpose-built for vector search
- Lightweight and developer-friendly
- Simple Docker deployment
- Fast semantic similarity retrieval

It serves as the persistent vector store for the RAG pipeline.


# Why Sentence Transformers?

Embedding model used:

all-MiniLM-L6-v2


Reasons:

- Fast inference
- Small model size
- High-quality semantic embeddings
- Excellent performance for RAG applications

The same embedding model is used during ingestion and retrieval for embedding consistency.


# Idempotency Strategy

To avoid duplicate ingestion:

collection.get(ids=[doc_id])


The consumer checks whether a document already exists before storing it.

This prevents duplicate vector entries if messages are redelivered.


# Error Handling Strategy

The system implements:

- Try-except blocks
- RabbitMQ acknowledgements
- Message negative acknowledgements
- Logging
- Health checks in Docker Compose

This improves fault tolerance and observability.


# Scalability Considerations

This architecture is horizontally scalable because:

- Producers and consumers are decoupled
- Multiple consumers can process queue messages concurrently
- ChromaDB can be replaced with distributed vector databases
- Services are containerized


# Future Enhancements

Potential improvements:

- Kafka instead of RabbitMQ
- Kubernetes deployment
- GPU-based embedding generation
- LangChain integration
- Hybrid search
- Metadata filtering
- JWT authentication
- Redis caching
- CI/CD pipelines
- Monitoring with Prometheus & Grafana
- Document chunking
- Support for PDFs and DOCX files
- Streaming ingestion


# Example Workflow

1. Add a document to `raw_documents/`
2. Producer detects the file
3. Producer publishes message to RabbitMQ
4. Consumer receives message
5. Consumer generates embedding
6. Consumer stores embedding in ChromaDB
7. User queries retrieval API
8. Similar documents are returned



