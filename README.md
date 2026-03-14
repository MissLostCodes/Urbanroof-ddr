# UrbanRoof DDR -- AI-Powered Diagnostic Report Generator

An AI-powered **multi-agent system** that analyzes building inspection
reports and thermal imaging data to automatically generate a **Detailed
Diagnostic Report (DDR)**.

The system uses **LangGraph agent orchestration**, **multimodal LLM
reasoning**, and **computer vision analysis** to transform raw
inspection data into a structured, client‑ready diagnostic report.

------------------------------------------------------------------------

# Overview

This project converts:

-   **Inspection report PDFs**
-   **Thermal imaging reports**

Into a comprehensive diagnostic report that includes:

-   Area-wise observations
-   Root cause analysis
-   Severity assessment
-   Recommended remediation actions
-   Image evidence
-   Thermal anomaly detection

------------------------------------------------------------------------

# Key Features

## Multi-Agent Architecture

The system uses **LangGraph** to orchestrate multiple specialized
agents:

-   Observation extraction
-   Root cause analysis
-   Severity classification
-   Image reasoning
-   Thermal anomaly detection
-   Report generation

------------------------------------------------------------------------

## Multimodal Analysis

Processes both:

-   **Text data** -- inspection reports and observations
-   **Image data** -- thermal images and visual inspection photos

Using:

-   Computer vision heuristics
-   Multimodal LLM reasoning

------------------------------------------------------------------------

## Automated Report Generation

Generates a structured **Detailed Diagnostic Report (DDR)** containing:

-   Property Issue Summary
-   Area-wise Observations
-   Probable Root Cause
-   Severity Assessment
-   Recommended Actions
-   Missing Information
-   Automatically injected image evidence

------------------------------------------------------------------------

# Architecture

                START
                  │
        ┌─────────┴─────────┐
        │                   │
        ▼                   ▼
    ObservationAgent   ImageReasoningAgent
            │                   │
            ▼                   │
       RootCauseAgent           │
            │                   │
            ▼                   │
         SeverityAgent          │
            │                   │
            └─────────┬─────────┘
                      ▼
                  ReportAgent
                      ▼
              ReportRendererAgent
                      ▼
                     END

------------------------------------------------------------------------

# Pipeline Stages

### 1. Document Parsing

Extract text from inspection report PDFs

`tools/pdf_parser.py`

------------------------------------------------------------------------

### 2. Image Extraction

Extract thermal and inspection images from the thermal report

`tools/image_extractor.py`

------------------------------------------------------------------------

### 3. Observation Extraction

LLM extracts observations from inspection text

`agents/observation_agent.py`

------------------------------------------------------------------------

### 4. Root Cause Analysis

LLM determines probable cause of structural issues

`agents/rootcause_agent.py`

------------------------------------------------------------------------

### 5. Severity Assessment

LLM evaluates structural severity

`agents/severity_agent.py`

------------------------------------------------------------------------

### 6. Image Reasoning

Multimodal LLM analyzes images for:

-   Building area identification
-   Visible defects

Computer vision module detects **thermal anomalies**

`agents/image_reasoning_agent.py`\
`vision/thermal_analyzer.py`

------------------------------------------------------------------------

### 7. Report Generation

LLM generates DDR with structured sections and image placeholders

`agents/report_agent.py`

------------------------------------------------------------------------

### 8. Report Rendering

Deterministic renderer:

-   Injects images
-   Converts Markdown → HTML
-   Generates final PDF

`agents/report_renderer_agent.py`

------------------------------------------------------------------------

# Project Structure

    Urbanroof-ddr/
    │
    ├── agents/
    │   ├── observation_agent.py
    │   ├── rootcause_agent.py
    │   ├── severity_agent.py
    │   ├── image_reasoning_agent.py
    │   ├── report_agent.py
    │   └── report_renderer_agent.py
    │
    ├── tools/
    │   ├── pdf_parser.py
    │   ├── image_extractor.py
    │   ├── embeddings.py
    │   ├── vector_store.py
    │   └── utils.py
    │
    ├── vision/
    │   └── thermal_analyzer.py
    │
    ├── workflows/
    │   └── langgraph_pipeline.py
    │
    ├── schemas/
    │   ├── inspection_schema.py
    │   └── pipeline_state.py
    │
    ├── data/
    │   ├── inspection_report.pdf
    │   └── thermal_report.pdf
    │
    ├── extracted/
    │   └── images/
    │
    ├── output/
    │   └── final_report.pdf
    │
    ├── main.py
    ├── config.py
    └── README.md

------------------------------------------------------------------------

# Installation

### 1. Clone the Repository

``` bash
git clone https://github.com/yourusername/Urbanroof-ddr.git
cd Urbanroof-ddr
```

------------------------------------------------------------------------

### 2. Install Dependencies

``` bash
pip install -r requirements.txt
```

or

``` bash
uv add -r requirements.txt
```

------------------------------------------------------------------------

# Environment Variables

Create a `.env` file:

    GEMINI_API_KEY=your_api_key
    GEMINI_MODEL=gemini-1.5-pro

------------------------------------------------------------------------

# Running the Pipeline

``` bash
uv run main.py
```

or

``` bash
python main.py
```

For the Streamlit interface:

``` bash
uv run streamlit run app.py
```

------------------------------------------------------------------------

# Output

The pipeline generates:

    output/final_report.pdf

The report includes:

-   Structured observations
-   Severity classification
-   Recommended remediation actions
-   Embedded image evidence
-   Thermal anomaly insights

------------------------------------------------------------------------

# Technologies Used

  Technology   Purpose
  ------------ ------------------------------------
  LangGraph    Multi-agent workflow orchestration
  LangChain    LLM agent framework
  Gemini       Multimodal LLM reasoning
  OpenCV       Thermal anomaly detection
  PyMuPDF      PDF parsing
  WeasyPrint   PDF generation
  FAISS        Vector similarity search

------------------------------------------------------------------------

# Example Workflow

    Inspection Report + Thermal Images
            │
            ▼
         PDF Parsing
            │
            ▼
     Multi-Agent Reasoning
            │
            ▼
     Image + Text Analysis
            │
            ▼
     Structured DDR Report
            │
            ▼
            Final PDF

------------------------------------------------------------------------

# Future Improvements

-   Automated building area detection
-   Improved thermal image analysis using ML models
-   Interactive UI for inspection review
-   Real-time report generation dashboard
-   Retrieval-augmented reasoning using FAISS vector store

------------------------------------------------------------------------

# License

MIT License