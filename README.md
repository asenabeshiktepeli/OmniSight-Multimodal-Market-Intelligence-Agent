# OmniSight — Multimodal Market Intelligence Agent

**OmniSight** is an agentic, multimodal market intelligence system that combines: (1) web/browser exploration, (2) LLM reasoning (with a local mock fallback to keep the pipeline running without API quota), and (3) data/analytics & visualization for portfolio-ready insights.

You can run the full system end-to-end on your machine, or showcase the analytics layer separately on Kaggle with reproducible mock data.

---

## Key Features

- **Agent orchestration (CrewAI + LangGraph-ready)**
 A modular architecture designed to plug in real multi-agent flows later.

- **Local Mock/Simulation LLM layer**
 When external LLM APIs are unavailable or quota is exhausted, OmniSight continues with a deterministic-ish local simulator.

- **Browser automation layer (browser-use + Playwright-ready)**
 Designed to collect signals from web pages. (Current iteration uses mock signals for reliability.)

- **Kaggle-friendly analytics & visualizations**
 The notebook generates shareable plots (Seaborn/Matplotlib) from mock time-series indices.

---

## Repository Structure

```text
OmniSight/
├─ app.py
├─ src/
│  ├─ agents/
│  │  ├─ agent_orchestrator.py
│  │  └─ mock_llm.py
│  └─ analytics/
│     └─ market_dashboard.py
└─ notebooks/
   └─ omnisight_kaggle_analysis.ipynb
```

---

## Quick Start (Local Demo)

### 1) Run the agent + analytics pipeline

```bash
python app.py --query "OmniSight market intelligence for ecommerce pricing" --mode demo
```

### 2) Modes

- `demo`: mock crawl signals → analytics outputs
- `crawl`: same as demo for now (placeholder for browser crawling)
- `analyze`: returns an analysis context payload (for wiring to future LangGraph)

---

## Kaggle Demo Notebook

Open and run:

- `notebooks/omnisight_kaggle_analysis.ipynb`

The notebook creates a mock dataset from selected signals, then visualizes:

- KPI summary table
- Multi-line trend chart
- Correlation heatmap
- Scatter + regression for the strongest pair

This makes your Kaggle upload consistent, reproducible, and impressive even without live scraping.

---

## Roadmap (What’s Next)

- Add **ChromaDB** vector store for signal embeddings & retrieval.
- Replace mock signal collection with **browser-use + Playwright** crawling.
- Wire real **CrewAI + LangGraph** multi-step reasoning.
- Add configurable output artifacts (plots, tables, JSON reports).

---

## Türkçe Özet

**OmniSight**, web taraması + yerel simülasyon (LLM mock) + veri/analiz & görselleştirmeyi birleştiren ajan tabanlı bir pazar istihbaratı projesidir.

- API kotası bittiğinde sistem durmaz (local mock LLM katmanı devreye girer).
- Kaggle’da paylaşılabilir grafikler üretmek için notebook mock verilerle çalışır.

---

## Contributing

PR’lar ve öneriler memnuniyetle karşılanır. Lütfen yeni ajan adımları ve notebook çıktıları için örnek kullanım sağlayın.

