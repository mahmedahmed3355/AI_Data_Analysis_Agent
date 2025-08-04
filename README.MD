# 🏥 Medical Imaging Diagnosis Agent

An AI-powered medical image analysis application built using **Streamlit**, **Google Gemini**, and the **Agno Agent Framework**. This app allows users to upload medical images (X-ray, CT, MRI, etc.) and receive professional-level diagnostic reports — including visual analysis, key findings, and simplified patient explanations.

---

## 🚀 Features

### 📤 Upload Medical Images
- Accepts PNG, JPG, JPEG, DICOM formats
- Image resizing and enhancement for optimal analysis

### 🤖 AI-Powered Diagnosis
- Uses **Google Gemini (vision model)** for multimodal medical image interpretation
- Structured diagnostic responses including findings, severity, and differential diagnoses

### 🔍 Live Web Search
- Integrates **DuckDuckGo Search** for real-time literature, treatment guidelines, and medical references

### 📋 Structured Medical Report
- Follows standardized format with:
  - Modality & Region
  - Findings & Anomalies
  - Diagnosis with confidence
  - Patient-friendly explanation

### 🔐 Configurable API Keys
- Secure key entry via sidebar
- Works with `.env` or interactive UI

---

## 📸 Example Output

![app screenshot](docs/screenshot.png)

---

## 📁 Project Structure

```bash
medical-agent/
├── agents/
│   ├── assistant.py         # Defines Gemini-powered AI agent with tools
│   ├── user_proxy.py        # User interface proxy agent
├── tools/
│   └── image_analysis.py    # Custom tool to process and resize medical images
├── config/
│   └── config.py            # Loads API keys from .env
├── main.py                  # Streamlit application entry point
├── requirements.txt         # Project dependencies
├── .env.example             # Example environment configuration
└── README.md

