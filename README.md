# ✈️ Lutuverse Travel Concierge

A conversational travel assistant built with the **Google Agent Development Kit (ADK)** for [lutuverse.com](https://lutuverse.com). It helps travelers discover budget-friendly flights, optimize hotel stays, and maximize the redemption value of **World of Hyatt Category 1–4 Free Night Award Certificates**.

![Lutuverse Travel Concierge Demo](assets/demo.gif)

---

## 🌟 Key Features

* ✈️ **Flight & Weekend Trip Discovery**: Recommends top weekend getaways departing from your home airport (e.g. SFO) with real-time flight deals.
* 🏨 **Hyatt Category 4 Award Optimizer**: Calculates Cents Per Point (CPP) redemption value and compares cash rates vs. points to ensure maximum certificate value.
* 💱 **Currency Converter & Transit Transfers**: Converts expenses across JPY, EUR, IDR, GBP, CAD, AUD and recommends airport transfers (Narita Express, Tokyo Monorail, Schiphol Train, SFO BART).
* 🖼️ **AI Destination Previews**: Generates vibrant resort and destination images using `gemini-3.1-flash-lite-image` and serves public Cloud Storage URLs.
* 🍽️ **Allergy-Safe Dining**: Provides local dining guidance, safety tips, and translated dietary phrases (e.g., peanut, gluten, shellfish allergies).
* 🧮 **Code Sandbox Budget Analysis**: Uses `AgentEngineSandboxCodeExecutor` to run safe Python code for complex travel budget and out-of-pocket calculations.
* 📑 **RAG Document Retrieval**: Answers travel questions grounded on a serverless Vertex AI RAG Engine corpus.

---

## ☁️ Google Cloud & Vertex AI Architecture

| Tool / Service | Purpose in Agent |
| :--- | :--- |
| **Vertex AI Memory Bank** | Persists traveler preferences, home airport, loyalty certificates, and past itineraries across sessions. |
| **Cloud Firestore** | Stores Hyatt Category 4 property catalogues, night rates, and point redemption tiers. |
| **Google Cloud Storage (GCS)** | Hosts public media artifacts and AI-generated destination preview images. |
| **Vertex AI RAG Engine** | Serverless retrieval-augmented generation engine indexing travel literature and guides. |
| **Gemini Image Generation** | Uses `gemini-3.1-flash-lite-image` in global region for on-demand destination visual generation. |
| **A2UI Protocol (v0.8)** | Renders rich UI components (Cards, Columns, Rows, Dividers, Images) in ADK Web and custom frontends. |
| **Agent Platform (Agent Runtime)** | Deploys the ADK Reasoning Engine with A2A streaming communication support. |
| **Cloud Run** | Hosts the lightweight FastAPI proxy server and responsive chat web interface. |

---

## 🚀 Quick Start

### 1. Run Agent Playground Locally
```bash
uv run agents-cli playground --port 8085
```
Access the ADK Web Dev UI at `http://127.0.0.1:8085/dev-ui/?app=app`.

### 2. Run Web Frontend Locally
```bash
export AGENT_ENGINE_RESOURCE_NAME="projects/554792363214/locations/us-east1/reasoningEngines/8114976355126345728"
export AGENT_DIRECTORY="app"
export PORT=8080
cd frontend && uv run python main.py
```
Access the chat UI at `http://localhost:8080`.

### 3. Live Production Deployments
* **Agent Engine**: `projects/554792363214/locations/us-east1/reasoningEngines/8114976355126345728`
* **Cloud Run Frontend**: [https://travel-concierge-frontend-554792363214.us-east1.run.app](https://travel-concierge-frontend-554792363214.us-east1.run.app)
