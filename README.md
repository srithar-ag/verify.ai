# ⚡ VERIFY.AI // Local Customer Experience (CX) AI-Judge Engine

An automated, enterprise-grade continuous compliance and quality assurance (QA) pipeline built to audit 100% of customer support transcripts using localized open-source large language models (LLMs).

---

## 🎯 Executive Overview

Modern customer support networks handle thousands of interactions daily. Traditional human auditing is severely constrained by bandwidth, typically sampling less than 2% of total logs. This creates massive exposure to compliance anomalies, policy deviations, and AI hallucinations if generative customer agents go unmonitored.

**VERIFY.AI** shifts enterprise risk management from random manual sampling to a **continuous 100% automated auditing workflow**. Operating natively on local consumer hardware, the system computes deterministic metrics across data logs to isolate compliance breaches instantly—with **zero cloud data leaks** and **zero external API costs**.

---

## 🛠️ Core Technology Stack

* **Frontend Framework:** `Streamlit` (Injected with premium custom glassmorphic styling overrides)
* **Evaluation Framework:** `DeepEval` (Industry-standard automated LLM alignment system)
* **Orchestration Layers:** `LangChain Ollama` (`OllamaLLM` package interface)
* **Local Neural Engine:** `Ollama` hosting an edge-optimized **Llama 3.2 (3B)** model weights profile

---

## 📊 Evaluation Framework (The RAG Triad)

The engine moves past unreliable phrase-matching scripts by validating the semantic accuracy of interactions across two independent evaluation layers:

### 1. Groundedness (Faithfulness)
Ensures that the support representative or chatbot stays 100% faithful to corporate policy documentation. The judge model breaks the response into atomic facts and scores them against the company fact sheet.
$$\text{Groundedness Score} = \frac{\text{Number of Verified Factual Statements}}{\text{Total Statements Extracted}}$$

### 2. Answer Relevancy
Assesses whether the support response provides high-value helpfulness and explicitly matches the customer's core query, routing out generic or unhelpful brush-offs.

---

## 🚀 Local Installation & Deployment

Follow these quick setup steps to deploy the application pipeline on your local architecture:

### 1. Clone the Repository & Initialize Environment
```bash
cd cx-ai-evaluator
