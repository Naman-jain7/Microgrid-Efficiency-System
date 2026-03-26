# Microgrid Efficiency System

A computer vision–based system for classifying solar panel conditions into multiple categories, combined with a Django-based user interface and WhatsApp integration for notifications.

---

## Problem Statement

Solar panel efficiency is highly sensitive to surface conditions such as dirt, snow, or physical damage. Manual inspection is slow and error-prone.

This project automates detection by classifying solar panel images into predefined categories, enabling faster maintenance decisions and improved energy efficiency.

---

## 💡 Demo / Usage

### Run Django Server

```bash
python manage.py runserver 8000
```

---

### Expose Server via Ngrok (for WhatsApp integration)

```bash
ngrok http 8000
```

* Copy the generated HTTPS URL
* Add it to your `.env` file
* Send **"join wait-refer"** to Twilio WhatsApp sandbox to enable messaging

---

## Features

* Image classification of solar panels into:

  * bird-drop
  * clean
  * dusty
  * electrical-damage
  * physical-damage
  * snow-covered
* Deep learning models (ConvNeXt, TCN)
* Django-based user authentication system
* WhatsApp integration using Twilio
* End-to-end ML pipeline from preprocessing to deployment
* Model explainability using Grad-CAM to visualize decision regions

---

## Project Structure

```
Microgrid-Efficiency-System
├─ backend
│  ├─ database.py
│  ├─ notification.py
│  └─ utils.py
├─ dashboard
│  ├─ admin.py
│  ├─ apps.py
│  ├─ migrations
│  │  └─ __init__.py
│  ├─ models.py
│  ├─ tests.py
│  ├─ urls.py
│  ├─ views.py
│  └─ __init__.py
├─ helper2.txt
├─ manage.py
├─ README.md
├─ README2.md
├─ requirements.txt
├─ static
│  ├─ css
│  │  ├─ about.css
│  │  ├─ dashboard.css
│  │  ├─ forgot_password.css
│  │  ├─ login.css
│  │  ├─ notifications.css
│  │  ├─ prediction.css
│  │  ├─ reset_password.css
│  │  ├─ signup.css
│  │  └─ surveillance.css
│  └─ images
│     ├─ city.png
│     ├─ logo.png
│     ├─ panel.png
│     ├─ validation-curve.png
│     └─ whatsapp-logo.png
├─ sunshare
│  ├─ asgi.py
│  ├─ settings.py
│  ├─ urls.py
│  ├─ wsgi.py
│  └─ __init__.py
├─ templates
│  ├─ about.html
│  ├─ dashboard.html
│  ├─ forgot_password.html
│  ├─ home.html
│  ├─ login.html
│  ├─ notifications.html
│  ├─ prediction.html
│  ├─ reset_password.html
│  ├─ signup.html
│  └─ surveillance.html
├─ test_imgs
│  ├─ bird_test_img.jpg
│  ├─ clean_test_img.jpg
│  └─ dirty_test_img.png
└─ users
   ├─ admin.py
   ├─ apps.py
   ├─ migrations
   │  ├─ 0001_initial.py
   │  ├─ 0002_user_notifications.py
   │  ├─ 0003_report.py
   │  └─ __init__.py
   ├─ models.py
   ├─ tests.py
   ├─ urls.py
   ├─ views.py
   └─ __init__.py
```

---

## Dataset

Dataset consists of labeled solar panel images:

* bird-drop: 204 images
* clean: 205 images
* electrical-damage: 206 images
* physical-damage: 205 images
* snow-covered: 205 images

(Type: Image dataset)

---

## Pipeline Overview

1. Image preprocessing (resizing, normalization, augmentation)
2. Dataset splitting (train/validation/test)
3. Model training (ConvNeXt / TCN architectures)
4. Model evaluation using classification metrics
5. Integration with Django backend
6. Deployment with WhatsApp notification support

---

## Model Details

* Models:

  * ConvNeXt (for image feature extraction)
  * Temporal Convolutional Network (TCN)

* Metrics:

  * ROC-AUC
  * F1 Score

These models are chosen for their ability to capture spatial (ConvNeXt) and sequential/feature dependencies (TCN).

---

## Explainability

The system incorporates **Grad-CAM (Gradient-weighted Class Activation Mapping)** to provide visual explanations for model predictions.

* Generates heatmaps highlighting regions of the image influencing the model's decision
* Helps verify whether predictions are based on actual defects (e.g., dust, damage)
* Improves transparency and trust in the model's outputs
* Useful for debugging misclassifications and model validation

Grad-CAM is applied on the final convolutional layers of the ConvNeXt model to capture spatial importance effectively.

---

## API / System Interaction

* Users register/login via Django UI
* Upload solar panel images
* Model returns predicted class
* Notifications can be sent via WhatsApp (Twilio integration)

---

## Installation

```bash
git clone <repo-url>
cd microgrid-efficiency-system

python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

pip install -r requirements.txt
```

Set up environment variables (`.env`):

* Twilio credentials
* Ngrok HTTPS URL

Apply migrations:

```bash
python manage.py migrate
```

---

## 💻 Tech Stack

* **Primary Languages:** Python 3.12+
* **Framework/Libraries:** Django, TensorFlow 2.20.0, NumPy, Pandas
* **Model Architectures:** ConvNeXt, TCN
* **Build System:** pip


---

## Future Work

* Real-time video-based inspection
* Model optimization for edge deployment
* Dashboard for analytics and monitoring
* Docker-based deployment