# <center>**`LangGraph-powered RAG API with FastAPI`**</center>

#### **Purpose**:

The goal of this project is to build a production-ready RAG (Retrieval-Augmented Generation) system. A production-ready system have to be robust and scalable. Thus our production-ready RAG system goes behond connecting an LLM to a vector database. It implements sessions management, persit chat histories, manage documents and is scalable. In this `production-ready Retrieval-Augmented Generation (RAG) system`, we will focus on how to integrate LangGraph with FastAPI to create a robust, scalable architecture.

#### **What we'll build**:

- Session Management: Supports multiple users with proper session isolation.

- Chat History Logging: Persists conversation data in a database (Sqlie, PostgerSQL, ...) for later retrieval or analysis.

- Document Management API: Offers full CRUD (Create, Read, Update, Delete) capabilities for managing contents in the vector store.

- Modular Architecture: Designed for clean, maintainable, and scalable code structuring.

- LangGraph Integration: Orchestrates workflows and manages stateful conversation flows using LangGraph. 


#### **Architecture**:

```
FastAPI App  ↔  LangGraph Agent  ↔  Vector Store
```

- **FastAPI** serves as the REST API layer that handles HTTP requests, user sessions, and the orchestration interface.

- **LangGraph Agent** handles the conversation logic, stateful graph flows, and routing between retrieval and generation steps.

- **Vector Store** holds the document embeddings and text chunks for retrieval.


#### **Constraints**:

 - None


#### **Tools**:

 - Use local **ollama** model

#### **Requirements**:
 - Make it work as expected


#### **How to run**:

 - Run FastAPI backend:
 
 ```
 uvicorn backend.app.main:app --reload --port 8000
 ````

