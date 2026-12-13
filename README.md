# 🦴 OsteoVision
### Explainable AI for Knee X-Ray Classification

OsteoVision is an academic deep learning project designed to classify knee X-ray images into three categories: **Normal, Osteopenia, and Osteoporosis**.

The system combines **ConvNeXt-Tiny** for image classification with **Grad-CAM** for visual explainability, presenting predictions through a web-based application.

Its primary objective is to improve the interpretability of AI-based predictions by highlighting the image regions that influence the model's classification.

---

## 📸 Application Preview

| Website Interface | Prediction Result |
|---|---|
| ![Homepage](homepage.jpg) | ![Prediction](result.jpg) |

---

## ✨ Key Features

- 🩻 Classifies knee X-ray images into three categories.
- 🧠 Uses a deep learning architecture based on ConvNeXt-Tiny.
- 📊 Displays prediction confidence scores.
- 🔥 Generates Grad-CAM heatmaps to visualize influential image regions.
- ⚠️ Presents risk-related information based on application logic.
- 📄 Generates downloadable PDF reports.

---

## 🔬 Project Workflow

### 1. Dataset Preparation

The project uses a preprocessed dataset containing 1,548 knee X-ray images across three classes.

| Class | Images |
|---|---:|
| Normal | 456 |
| Osteopenia | 685 |
| Osteoporosis | 407 |
| **Total** | **1,548** |

Data preparation includes resizing, RGB conversion, normalization, augmentation, and duplicate handling.

### 2. Model Development

Three deep learning architectures were explored:

- DenseNet-121
- ConvNeXt-Tiny
- ConvNeXtV2-Tiny

ConvNeXt-Tiny was selected based on its evaluation performance.

### 3. Explainable AI

Grad-CAM is integrated to generate visual heatmaps highlighting image regions that influence the model's predictions.

### 4. Web Application

The trained model's inference workflow is integrated into a web-based application using React and Vite, supported by a FastAPI backend.

---

## 📊 Model Performance

| Evaluation Metric | ConvNeXt-Tiny |
|---|---:|
| Test Accuracy | **84.81%** |
| F1-Score | **83.55%** |
| ROC-AUC | **93.21%** |

These metrics represent the model's reported performance on the project's evaluation dataset and do not establish clinical diagnostic accuracy.

---

## 🛠️ Technology Stack

**Programming & Machine Learning**
- Python
- PyTorch
- torchvision
- Pillow

**Deep Learning & Explainability**
- ConvNeXt-Tiny
- Grad-CAM

**Backend**
- FastAPI

**Frontend**
- React
- Vite

**Model & Deployment Resources**
- Hugging Face

---

## 🏗️ System Architecture

```text
Knee X-ray Upload
       ↓
React + Vite Interface
       ↓
FastAPI Backend
       ↓
Image Preprocessing
       ↓
ConvNeXt-Tiny Model
       ↓
Class Prediction + Confidence
       ↓
Grad-CAM Visualization
       ↓
Results + PDF Report
```

---

## 🚀 Application Status

- Frontend: Deployed
- Backend: Runs in the configured local environment.
- Model: Trained and evaluated.
- Explainability: Grad-CAM integrated.
- PDF Reporting: Implemented.

---

## ⚠️ Disclaimer

OsteoVision is an academic and research project, not a clinically validated diagnostic system. Its predictions and visual explanations may be inaccurate and must not be used for medical diagnosis or treatment decisions.

All medical images should be interpreted by qualified healthcare professionals.

---

**OsteoVision — Making AI-based knee X-ray classification more understandable through explainable deep learning.**