# 🤝 AI Multi-Agent Collaboration Swarm

An autonomous content production and research pipeline that choreographs a digital workforce of specialized AI agents. Built using Python, Streamlit, and the Google Gemini 2.5 Flash model.

## 🚀 System Architecture

Unlike standard single-prompt chatbot architectures, this system distributes complex tasks sequentially across a cooperative network of specialized agents:

1. **Agent 1: Lead Researcher (`researcher_agent`)**
   * **Role:** An analytical, data-driven researcher.
   * **Task:** Ingests a broad user topic, breaks it down into core sub-themes, and compiles an exhaustive, structured raw fact-sheet filled with technical nuances and trends.
2. **Agent 2: Senior Editor & Writer (`writer_agent`)**
   * **Role:** A premium technical writer and layout designer.
   * **Task:** Ingests the raw fact-sheet from the Researcher, critiques its readability, restructures the data into a compelling narrative, and formats it using advanced Markdown styles for the final publication.

## 🛠️ Tech Stack

* **Frontend UI:** Streamlit (Dynamic layout modules)
* **Orchestration & AI Engine:** Google Gemini SDK (`gemini-2.5-flash`)
* **Environment Security:** Python-dotenv