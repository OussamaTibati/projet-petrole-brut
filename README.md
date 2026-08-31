# Oil Market Intelligence Platform

An end-to-end Data & AI platform for oil market analysis, combining automated market data collection, time-series forecasting, Retrieval-Augmented Generation (RAG), and an interactive web application.

## Overview

The Oil Market Intelligence Platform is designed to transform raw oil market data into actionable insights.

The project integrates several Data & AI components into a complete pipeline:

- Automated Brent crude oil price collection
- Historical data processing
- Time-series forecasting
- REST API for prediction services
- RAG-based conversational assistant
- Semantic search with vector embeddings
- Local Large Language Model integration
- Interactive web interface

The objective is to demonstrate how data engineering, machine learning and generative AI can be combined within a single end-to-end application.

## Architecture

```text
OilPriceAPI
     |
     v
Data Collection
     |
     v
Historical Oil Data
     |
     +--------------------+
     |                    |
     v                    v
Forecasting           RAG Pipeline
Prophet               Embeddings
     |                Vector Search
     v                    |
Prediction API            v
     |                 Local LLM
     |                    |
     +---------+----------+
               |
               v
          Web Application
               |
               v
          React Frontend
```

## Main Features

### Automated Data Collection

The data collection pipeline retrieves the latest Brent crude oil price from OilPriceAPI and stores historical observations for downstream analysis.

API credentials are managed through environment variables and are never stored directly in the source code.

### Oil Price Forecasting

Historical oil prices are processed and used to generate future price forecasts using Facebook Prophet.

The forecasting component produces:

- Point forecasts
- Lower confidence bounds
- Upper confidence bounds
- Multi-day price projections

Forecasting functionality is exposed through an API for integration with other applications.

### RAG-Based Market Assistant

The project includes a Retrieval-Augmented Generation pipeline for querying historical oil market information using natural language.

The pipeline combines:

- Sentence Transformers
- Semantic embeddings
- ChromaDB vector search
- Context retrieval
- Temporal filtering
- Local LLM inference

This architecture allows the assistant to retrieve relevant market observations before generating an answer.

### Web Application

A web layer exposes the AI services and connects them to an interactive frontend.

The application combines forecasting and conversational AI capabilities in a single interface.

## Technology Stack

| Area | Technologies |
|---|---|
| Language | Python |
| Data Processing | Pandas, NumPy |
| Forecasting | Prophet |
| Machine Learning | Scikit-learn |
| Embeddings | Sentence Transformers |
| Vector Database | ChromaDB |
| Generative AI | RAG, TinyLlama, llama.cpp (optional local runtime)|
| Backend | Flask |
| Frontend | React |
| API Integration | Requests |
| Configuration | python-dotenv |

## Project Structure

```text
projet-petrole-brut/
├── application_web/       # Flask application and RAG chatbot
├── collecte_donnees/      # Oil market data collection
├── frontend-aza/          # React frontend
├── modele_prediction/     # Forecasting and prediction API
├── preparation_rag/       # Embeddings and vector preparation
├── docs/
│   └── screenshots/       # Portfolio screenshots
├── tests/                 # Automated tests
├── .env.example           # Environment configuration template
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/OussamaTibati/projet-petrole-brut.git
cd projet-petrole-brut
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

### Optional Local LLM Support

The core project can be installed without a local LLM runtime.

To enable local TinyLlama inference through `llama.cpp`, install the optional dependencies:

```bash
pip install -r requirements-llm.txt
```

> `llama-cpp-python` may require additional build tools depending on the operating system and Python environment.


## Environment Configuration

Create a `.env` file from the provided template:

```bash
cp .env.example .env
```

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Configure your OilPriceAPI key:

```env
OILPRICE_API_KEY=your_api_key_here
```

> Never commit the `.env` file or real API credentials.

## Running the Data Collection Pipeline

```bash
python collecte_donnees/run_collecte.py
```

The script retrieves the latest Brent crude oil price and stores the observation in the historical dataset.

## Roadmap

The project is being progressively upgraded toward a production-oriented Data & AI architecture.

Planned improvements include:

- Forecasting model evaluation and benchmarking
- RAG evaluation metrics
- Improved retrieval and reranking
- Automated testing
- API health checks
- Docker containerization
- CI/CD pipeline
- Improved project modularity
- Cloud deployment
- Interactive analytics dashboard

## Security

Sensitive credentials are loaded through environment variables.

The repository provides `.env.example` for configuration while `.env` and other local environment files are excluded from version control.

## Author

**Oussama Tibati**

Data & AI Engineer — Big Data, Machine Learning, Generative AI & Analytics

GitHub: `OussamaTibati`