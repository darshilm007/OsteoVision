
# 🦴 OsteoVision
### Explainable AI for Knee X-Ray Classification

OsteoVision is an academic AI project that uses deep learning to classify knee X-ray images into **Normal, Osteopenia, and Osteoporosis** categories.

It combines **ConvNeXt-Tiny** for image classification and **Grad-CAM** for visual explanations, presenting predictions through a web-based application.

The goal is to make AI-generated predictions easier to understand by showing not only *what* the model predicts, but also *which image regions influenced its prediction*.

---

## 📸 Application Preview

<!-- Replace these paths with your actual website screenshots -->

| Website Interface | Prediction Result |
|---|---|
| ![Homepage](homepage.jpg) | ![Prediction](result.jpg) |

---

## ✨ What It Does

- 🩻 Classifies knee X-rays into three categories.
- 🧠 Uses a deep learning model based on ConvNeXt-Tiny.
- 📊 Displays prediction confidence.
- 🔥 Generates Grad-CAM heatmaps to visualize influential image regions.
- ⚠️ Presents risk-related information based on application logic.
- 📄 Generates downloadable PDF reports.

---

## 🔬 From Dataset to Prediction

**1. Dataset Preparation**

Worked with a preprocessed dataset of 1,548 knee X-ray images across three classes.

| Class | Images |
|---|---:|
| Normal | 456 |
| Osteopenia | 685 |
| Osteoporosis | 407 |
| **Total** | **1,548** |

Images were prepared through resizing, RGB conversion, normalization, augmentation, and duplicate handling.

**2. Model Development**

Explored three architectures:

- DenseNet-121
- ConvNeXt-Tiny
- ConvNeXtV2-Tiny

ConvNeXt-Tiny was selected based on evaluation performance.

**3. Explainability**

Integrated Grad-CAM to generate heatmaps showing image regions that influenced the model's predictions.

**4. Web Application**

Connected the model inference workflow to a web interface built with React and Vite, with a FastAPI backend.

---

## 📊 Model Results

| Metric | ConvNeXt-Tiny |
|---|---:|
| Test Accuracy | **84.81%** |
| F1-Score | **83.55%** |
| ROC-AUC | **93.21%** |

These are the reported results from the project's model evaluation. They do not establish clinical diagnostic accuracy.

---

## 🛠️ Tech Stack

**Python · PyTorch · ConvNeXt-Tiny · Grad-CAM · FastAPI · React · Vite · torchvision · Pillow · Hugging Face**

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

## 👨‍💻 Project Information

- **Project:** Academic team project
- **Domain:** Deep Learning, Computer Vision, Explainable AI
- **My Role:** Team leadership and machine learning development
- **Application Status:** Frontend deployed; backend runs in the configured local environment.

---

## ⚠️ Disclaimer

OsteoVision is an academic and research project, not a clinically validated diagnostic system. Its predictions and heatmaps may be inaccurate and must not be used for medical diagnosis or treatment decisions. Medical images should be interpreted by qualified healthcare professionals.

---

**OsteoVision — Making AI-based knee X-ray classification more understandable through explainable deep learning.**
