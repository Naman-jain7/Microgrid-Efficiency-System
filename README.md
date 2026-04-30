# 🔋 Microgrid Efficiency & Solar Health Monitoring System

[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)](https://www.tensorflow.org/)
[![Supabase](https://img.shields.io/badge/Supabase-3ECF8E?style=for-the-badge&logo=supabase&logoColor=white)](https://supabase.com/)
[![Hugging Face](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-Models-yellow?style=for-the-badge)](https://huggingface.co/naman-jain7/convnext-solar-panel-defect-classifier-v1)

An end-to-end AI-powered system designed to maximize microgrid efficiency through **Solar Panel Defect Classification** (Computer Vision) and **Power Demand Forecasting** (Time Series Analysis). 

Integrated with a high-performance **FastAPI** backend, **Supabase** for secure data management, and **Twilio** for real-time WhatsApp notifications to maintenance teams.

---

## 🎯 Problem Statement

Solar panel efficiency is highly sensitive to surface conditions such as dirt, snow, or physical damage. Manual inspection of large solar farms is slow, labor-intensive, and error-prone. This project automates the detection process by classifying solar panel images into predefined defect categories, enabling faster maintenance decisions, improving energy efficiency, and preventing potential hazards or power drops in the microgrid.

---

## 🗂️ Dataset

The dataset used for training the computer vision models consists of labeled solar panel images across six categories. 

- **Source:** [Kaggle - Microgrid Efficiency System Dataset](https://www.kaggle.com/datasets/namanjain321/microgrid-efficiency-system)
- **Categories:**
  - Bird-drop
  - Clean
  - Dusty
  - Electrical-damage
  - Physical-damage
  - Snow-covered
- **Size:** Balanced dataset with roughly 200+ images per class.

---

## ⚙️ Methodology

The system operates through an end-to-end pipeline, processing sensor and visual data, executing ML predictions, and delivering alerts.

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

## 🧠 Model Details

### 🖼️ Solar Panel Defect Classification (Computer Vision)
- **Primary Architecture:** ConvNeXt (State-of-the-art Convolutional Neural Network).
- **Other Models Explored:** VGG16, VGG19, MobileNet v2, Inception v3, Xception, Resnet101, EfficientNet b3, DenseNet.
- **Explainability:** Integrated **Grad-CAM** to visualize regions of interest (ROI), ensuring model transparency and trust for maintenance teams.
- **Weights:** [Hosted on Hugging Face](https://huggingface.co/naman-jain7/convnext-solar-panel-defect-classifier-v1).

### 📈 Power Demand Forecasting (Time Series)
- **Architecture:** Temporal Convolutional Network (TCN).
- **Input:** 96-step sliding window for accurate sequential data capturing.
- **Goal:** Predict microgrid power demand to optimize energy distribution and storage.

---

## 📊 Results

We experimented with several architectures to find the best balance of accuracy and efficiency. **ConvNeXt** and **DenseNet** showed the best overall performance.

### Model Comparison

| Model | Test Accuracy | Test Loss |
| :--- | :---: | :---: |
| **ConvNeXt (TF)** | **97.18%** | **0.5261** |
| ConvNeXt (PyTorch Optimized) | 91.87% | 0.6365 |
| DenseNet | 93.90% | 0.2791 |
| Xception | 93.66% | 0.5587 |
| Inception v3 | 87.32% | 0.7374 |
| EfficientNet b3 | 87.03% | 0.7364 |
| Resnet101 | 85.94% | 0.4072 |
| MobileNet v2 | 85.95% | 0.7239 |
| VGG19 | 80.54% | 0.7275 |
| VGG16 | 78.92% | 0.6977 |

### ConvNeXt Classifier Performance
The ConvNeXt (TF) model achieves high precision and recall (F1-Score ~ 0.96) across all solar defect categories.

<p align="center">
  <img src="outputs/convnext/tf_model/roc.png" width="45%" alt="ROC Curve" />
  <img src="outputs/convnext/tf_model/conf_matrix.png" width="45%" alt="Confusion Matrix" />
</p>

### ⚡ Performance Optimization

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

## 📂 Project Structure

```bash
Microgrid-Efficiency-System
├── app/                  # FastAPI Application
│   ├── api/routes        # Router endpoints (auth, dashboard, surveillance, etc.)
│   ├── core/             # Auth, DB Config, Supabase wrappers
│   ├── services/         # Business logic (ML, DB, Storage)
│   ├── schemas/          # Pydantic models
│   ├── static/           # Static assets
│   ├── templates/        # HTML templates for the UI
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
- **API Backend:** FastAPI, Uvicorn, Jinja2
- **Database & Auth:** Supabase (PostgreSQL), JWT
- **Observability:** MLflow, DagsHub
- **Notifications:** Twilio (WhatsApp API)
- **Explainability:** OpenCV, Grad-CAM

---

## 📥 Installation and Setup

### 1. Prerequisites
- Python 3.12+
- Twilio & Supabase accounts (for integration)

### 2. Installation
Clone the repository and install the required dependencies:
```bash
git clone https://github.com/naman-jain7/Microgrid-Efficiency-System.git
cd Microgrid-Efficiency-System

# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. External Assets
- **Dataset:** Download the training dataset from [Kaggle](https://www.kaggle.com/datasets/namanjain321/microgrid-efficiency-system).
- **Models:** The pre-trained weights for ConvNeXt and TCN can be downloaded from the [Hugging Face Repository](https://huggingface.co/naman-jain7/convnext-solar-panel-defect-classifier-v1).

### 4. Environment Variables
Set up environment variables (`.env`):
- Supabase credentials (URL and KEY)
- Twilio credentials
- Ngrok HTTPS URL

---

## 💻 Usage Examples

### Running the API Server
Start the FastAPI server locally:
```bash
uvicorn app.main:app --reload
```
- **Web Interface:** Access the main dashboard at `http://localhost:8000/`.
- **API Documentation:** Interactive Swagger API docs are available at `http://localhost:8000/docs`.

### Web Interface Routes
The application provides several functional views:
- `/dashboard`: Overview of system status and power demand forecasting.
- `/surveillance`: Solar panel visual inspection using the defect classifier.
- `/analytics`: Deeper data analysis and visualization.
- `/notifications`: View alerting history and configure triggers.

### Real-time Alerts via Twilio
- **Alerting:** Real-time WhatsApp notifications are sent via Twilio when critical defects are identified.
- *Note:* To receive messages in development, send "**join wait-refer**" to the Twilio WhatsApp sandbox number.

---

## 🔍 Model Explainability (Grad-CAM)
The system doesn't just provide a label; it explains **why**. Using Grad-CAM, we generate heatmaps on solar panel images to show exactly where the model detected dust, snow, or damage. This is critical for industrial applications where "Black Box" AI is not acceptable.

---

## 🚀 Future Work
- **Real-time Video-based Inspection:** Extend image classification to continuous video streams from drone footage.
- **Model Optimization for Edge:** Convert models using TFLite/ONNX or quantization for deployment on low-power edge devices directly on the microgrid.
- **Docker-based Deployment:** Fully containerize the application stack for easier cloud orchestration.
- **Cloud Scaling:** Distribute the ML inference load using cloud-native auto-scaling for the API endpoints.

---

## 🤝 Contact & Contributions
Developed by [Naman Jain](https://github.com/naman-jain7).
Feel free to open an issue or reach out for collaboration on sustainable energy AI!
