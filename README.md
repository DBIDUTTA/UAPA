# 🤖 Universal AI Procurement Assistant (UAPA)

An AI-powered multi-agent procurement assistant that converts natural
language procurement requests into intelligent purchasing
recommendations by combining AI planning, web search, product
extraction, ranking, and decision making.

> **Current Demonstration Domain:** Gaming Laptop Procurement\
> **Architecture:** Domain-agnostic and easily extensible to other
> procurement domains.

------------------------------------------------------------------------

# Problem Statement

Selecting the right product often requires manually searching multiple
vendors, comparing specifications, checking availability, and evaluating
trade-offs. This process is repetitive, time-consuming, and difficult to
scale.

UAPA automates this workflow using specialized AI agents that understand
user intent, discover products, extract structured information, rank
alternatives, and recommend the best procurement option.

------------------------------------------------------------------------

# Why UAPA?

Although the current demonstration focuses on gaming laptops, the
architecture has been intentionally designed as a reusable procurement
framework.

By changing only prompts and search configuration, the same workflow can
support procurement for medical equipment, networking hardware,
industrial machinery, cloud infrastructure, office equipment, software
licenses, construction materials, and many other domains.

------------------------------------------------------------------------

# Technologies Used

## Frontend

-   HTML
-   CSS
-   Bootstrap 5
-   JavaScript

## Backend

-   FastAPI
-   Python

## AI & Orchestration

-   LangGraph
-   LangChain
-   Groq (Llama 3.3 70B Versatile)
-   Gemini (supported through modular LLM factory)

## Search & Extraction

-   Tavily Search
-   HTTPX
-   Trafilatura
-   Pydantic

------------------------------------------------------------------------

# Repository Structure

``` text
UAPA/
│
├── app/
│   ├── agents/
│   ├── connectors/
│   ├── config/
│   ├── graph/
│   ├── models/
│   ├── prompts/
│   ├── services/
│   └── main.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── scripts.js
│
├── requirements.txt
├── README.md
└── .env
```

------------------------------------------------------------------------

# End-to-End Architecture

``` text
User Query
   │
Planner Agent
   │
Constraint Extraction
   │
Research Planner
   │
Tavily Search
   │
HTTPX + Trafilatura Extraction
   │
Marketplace Connector
   │
Ranking Agent
   │
Decision Agent
   │
Recommended Product
```

------------------------------------------------------------------------

# Features

-   Natural language procurement
-   Multi-agent AI workflow
-   Modular LLM Factory
-   Support for Groq and Gemini providers
-   Tavily-powered vendor discovery
-   Structured product extraction
-   AI ranking and recommendation
-   Interactive Bootstrap frontend
-   Domain-independent architecture

------------------------------------------------------------------------

# Flexibility of the System

-   **LLM Flexibility:** Switch between Groq and Gemini through
    configuration without changing planner, ranking, or decision logic.
-   **Search Flexibility:** Tavily can be replaced with another search
    provider by modifying only the Search Connector.
-   **Extraction Flexibility:** HTTPX + Trafilatura can later be
    replaced with official marketplace APIs without changing the AI
    workflow.
-   **Prompt-driven Design:** Planner, Constraint Extractor, and Ranking
    Agents can be adapted to new domains by updating prompts rather than
    rewriting application logic.

------------------------------------------------------------------------

# Running the Application

## 1. Clone the repository

``` bash
git clone <repository-url>
cd UAPA
```

## 2. Install dependencies

``` bash
pip install -r requirements.txt
```

## 3. Configure API Keys

Create a `.env` file.

``` env
GROQ_API_KEY=YOUR_GROQ_KEY
TAVILY_API_KEY=YOUR_TAVILY_KEY
# Gemini support is optional
GEMINI_API_KEY=YOUR_GEMINI_KEY
```

## 4. Start the backend

``` bash
uvicorn app.main:app --reload
```

Backend: `http://127.0.0.1:8000`

Swagger: `http://127.0.0.1:8000/docs`

## 5. Launch the frontend

Open:

`frontend/index.html`
Open **another terminal** and run:

```bash
cd frontend
python -m http.server 5500
```

Then open:

```
http://localhost:5500
```

> **Important:** The frontend communicates with the FastAPI backend.
> Keep the backend running while testing the application.

------------------------------------------------------------------------

# Testing the Application

Example query:

> Best gaming laptop under ₹100000 with RTX 4060 and 16GB RAM

The application will:

1.  Understand the procurement request.
2.  Extract procurement constraints.
3.  Search online marketplaces.
4.  Extract structured product information.
5.  Rank products.
6.  Recommend the best option.
7.  Display alternatives.

------------------------------------------------------------------------

# Extending Beyond Gaming Laptops

Supported future domains include:

-   Medical equipment
-   Networking devices
-   Industrial machinery
-   Office equipment
-   Software licenses
-   Cloud infrastructure
-   Construction materials

Only the following components typically require updates:

  Component                     Required Change
  ----------------------------- -------------------------
  Planner Prompt                Domain planning
  Constraint Extractor Prompt   Domain constraints
  Ranking Prompt                Ranking criteria
  Search Connector              Search keywords or APIs

Everything else (frontend, backend, LangGraph workflow, extraction
pipeline, recommendation engine, and UI) remains unchanged.

------------------------------------------------------------------------

# Integration with Existing Platforms

UAPA can be integrated as an AI procurement layer with:

-   SAP Ariba
-   SAP ERP
-   Oracle ERP
-   Microsoft Dynamics
-   Coupa
-   Internal procurement portals
-   Vendor management systems
-   E-commerce platforms using official APIs

------------------------------------------------------------------------

# Future Improvements

-   Official marketplace APIs
-   Vendor reliability scoring
-   Delivery prediction
-   Price trend forecasting
-   ERP integration
-   RFQ generation
-   Inventory-aware procurement
-   Authentication & RBAC
-   Cloud deployment
-   Procurement analytics dashboard
-   Autonomous negotiation agent
-   Multi-language procurement

------------------------------------------------------------------------

# Current Limitations

-   Current demo focuses on gaming laptop procurement.
-   Uses web search and extraction rather than official marketplace
    APIs.
-   Recommendation quality depends on publicly available product
    information.
-   Enterprise authentication and workflow integration are outside the
    current scope.

