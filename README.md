# 🎧 Sales Coach AI (CRAG)

A portfolio project demonstrating Retrieval-Augmented Generation (RAG) and Corrective Retrieval-Augmented Generation (CRAG) using local LLMs, FAISS vector search, and intelligent web fallback.

## 🚀 Features

* PDF Knowledge Base Ingestion
* Semantic Search with FAISS
* HuggingFace Embeddings
* Local LLM using Qwen 2.5 via Ollama
* Corrective RAG (CRAG)
* Automatic Web Search Fallback
* Source Citations
* Streamlit User Interface
* Local-First Architecture

## 🏗 Architecture

User Question
↓
FAISS Retrieval
↓
CRAG Evaluator
↓
├─ Local PDF Knowledge
└─ Web Search Fallback
↓
Prompt Builder
↓
Qwen 2.5
↓
Answer + Citations

## 🛠 Tech Stack

* Python
* LangChain
* Ollama
* Qwen 2.5
* FAISS
* HuggingFace Embeddings
* Streamlit
* DuckDuckGo Search (DDGS)

## 📚 Knowledge Base

Source document:

* The Sales Game

Statistics:

* 157 Pages
* 1115 Chunks
* all-MiniLM-L6-v2 Embeddings

## 📂 Project Structure

crag/
├── app/
├── data/
├── vector_store/
├── requirements.txt
└── README.md

## ▶ Run Project

Create environment:

python -m venv myvenv

Activate:

source myvenv/bin/activate

Install dependencies:

pip install -r requirements.txt

Run application:

cd app
streamlit run app.py

## 🎯 Learning Outcomes

This project demonstrates:

* Document Ingestion
* Embeddings
* Vector Databases
* Retrieval Pipelines
* Prompt Engineering
* Corrective RAG
* Local LLM Integration
* AI Application Development
