# 🔋 Microgrid Efficiency & Solar Health Monitoring System

[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)](https://www.tensorflow.org/)
[![Supabase](https://img.shields.io/badge/Supabase-3ECF8E?style=for-the-badge&logo=supabase&logoColor=white)](https://supabase.com/)
[![Hugging Face](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-Models-yellow?style=for-the-badge)](https://huggingface.co/naman-jain7/convnext-solar-panel-defect-classifier-v1)

An end-to-end AI-powered system designed to maximize microgrid efficiency through **Solar Panel Defect Classification** (Computer Vision) and **Power Demand Forecasting** (Time Series Analysis). 

Integrated with a high-performance **FastAPI** backend, **Supabase** for secure data management, and **Twilio** for real-time WhatsApp notifications to maintenance teams.

---

## 🚀 Key Features

### 🖼️ Solar Panel Defect Classification (Computer Vision)
- **Architecture:** ConvNeXt (State-of-the-art Convolutional Neural Network).
- **Categories:** Bird-drop, Clean, Dusty, Electrical-damage, Physical-damage, Snow-covered.
- **Explainability:** Integrated **Grad-CAM** to visualize regions of interest (ROI), ensuring model transparency and trust for maintenance teams.
- **Weights:** [Hosted on Hugging Face](https://huggingface.co/naman-jain7/convnext-solar-panel-defect-classifier-v1).

### 📈 Power Demand Forecasting (Time Series)
- **Architecture:** Temporal Convolutional Network (TCN).
- **Input:** 96-step sliding window for accurate sequential data capturing.
- **Goal:** Predict microgrid power demand to optimize energy distribution and storage.

### 🛠️ Production-Ready Backend & Integration
- **REST API:** Robust endpoints built with FastAPI.
- **Auth & DB:** Secure JWT-based authentication and PostgreSQL storage via Supabase.
- **Cloud Registry:** Automated model logging and tracking using **MLflow** and **DagsHub**.
- **Alerting:** Real-time WhatsApp notifications via Twilio.
  - *Note:* To receive messages, send "**join wait-refer**" to the Twilio WhatsApp sandbox number.

---

## ⚡ Performance Optimization

One of the core technical achievements of this project is a **55% optimization in training efficiency** for the ConvNeXt model.

| Metric | Baseline | Optimized | Improvement |
| :--- | :---: | :---: | :---: |
| **Training Time** | 20 Minutes | **9 Minutes** | **55% Reduction** |
| **GPU Utilization** | Sub-optimal | **Saturated** | Efficient Hardware Usage |
| **Batch Strategy** | Standard | Adaptive / Higher | Improved Throughput |

**How it was achieved:**
- **Pipeline Optimization:** Refined data loading and preprocessing to eliminate CPU bottlenecks.
- **Batch Size Tuning:** Optimized batch sizes to saturate GPU memory without causing OOM.
- **Resource Management:** Improved GPU utilization through better memory mapping.

<p align="center">
  <img src="outputs/convnext/tf_model/training.png" width="45%" alt="Training Metrics" />
  <img src="outputs/convnext/tf_model/gpu1.png" width="45%" alt="GPU Utilization" />
</p>

---

## 📊 Model Evaluation

### ConvNeXt Classifier Performance
The model achieves high precision and recall across all solar defect categories, as shown by the ROC curves and Confusion Matrix below.

<p align="center">
  <img src="outputs/convnext/tf_model/roc.png" width="45%" alt="ROC Curve" />
  <img src="outputs/convnext/tf_model/conf_matrix.png" width="45%" alt="Confusion Matrix" />
</p>

---

## 🏗️ System Architecture

```mermaid
graph TD
    A[Solar Panels / Sensors] -->|Image/Data| B(FastAPI Backend)
    B --> C{ML Engine}
    C -->|ConvNeXt| D[Defect Classifier]
    C -->|TCN| E[Power Forecaster]
    B --> F[(Supabase DB)]
    B --> G[Twilio WhatsApp API]
    G --> H[Maintenance Team Alert]
    D --> I[Grad-CAM Heatmap]
```

---

## 📂 Project Structure

```bash
Microgrid-Efficiency-System
├── app/                  # FastAPI Application
│   ├── api/routes        # Router endpoints
│   ├── core/             # Auth, DB Config, Supabase wrappers
│   ├── services/         # Business logic (ML, DB, Storage)
│   ├── schemas/          # Pydantic models
│   ├── static/           # Static assets
│   ├── templates/        # HTML templates
│   └── main.py           # API Entry point
├── ml/                   # Machine Learning Pipeline
│   ├── cnn/              # ConvNeXt model architecture
│   ├── time_series/      # TCN model architecture
│   ├── train_cnn.py      # Vision training script
│   └── train_time_series.py  # Time series training script
├── backend/              # Messaging & Utilities
│   ├── notification.py   # WhatsApp/Twilio logic
│   └── utils.py          # Helper functions
├── test_imgs/            # Sample images for testing
├── outputs/              # Model results & heatmaps
├── reports/              # Analysis & PDF reports
├── hf_push.py            # Hugging Face deployment script
├── requirements.txt      # Project dependencies
└── README.md             # Project documentation
```

---

## 🛠️ Tech Stack

- **ML Frameworks:** TensorFlow / Keras, NumPy, Pandas, Scikit-learn
- **API Backend:** FastAPI, Uvicorn
- **Database & Auth:** Supabase (PostgreSQL), JWT
- **Observability:** MLflow, DagsHub
- **Notifications:** Twilio (WhatsApp API)
- **Explainability:** OpenCV, Grad-CAM

---

## 📥 Getting Started

### 1. Prerequisites
- Python 3.12+
- Hugging Face account (for weights)
- Twilio & Supabase accounts (for integration)

### 2. Installation
```bash
git clone https://github.com/naman-jain7/Microgrid-Efficiency-System.git
cd Microgrid-Efficiency-System
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Model Download
The pre-trained weights for ConvNeXt and TCN can be downloaded from:
👉 [Hugging Face Repository](https://huggingface.co/naman-jain7/convnext-solar-panel-defect-classifier-v1)

### 4. Run the Server
```bash
uvicorn app.main:app --reload
```
- **API Docs:** `http://localhost:8000/docs`

---

## 🔍 Model Explainability (Grad-CAM)
The system doesn't just provide a label; it explains **why**. Using Grad-CAM, we generate heatmaps on solar panel images to show exactly where the model detected dust, snow, or damage. This is critical for industrial applications where "Black Box" AI is not acceptable.

---

## 🤝 Contact & Contributions
Developed by [Naman Jain](https://github.com/naman-jain7).
Feel free to open an issue or reach out for collaboration on sustainable energy AI!
