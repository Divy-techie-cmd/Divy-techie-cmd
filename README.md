<!-- Animated header -->
<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f2027,50:203a43,100:2c5364&height=220&section=header&text=MLOps%20Monitoring%20System&fontSize=48&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=Predict%20model%20degradation%20before%20it%20hurts&descAlignY=58&descSize=18" alt="MLOps Monitoring System banner" />
</p>

<!-- Typing animation -->
<p align="center">
  <a href="https://github.com/Divya-techie-cmd">
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&pause=1000&color=2C9CF6&center=true&vCenter=true&width=700&lines=Production-Grade+MLOps+Monitoring;Detect+data+drift+and+model+decay;Compare+4+ML+models+with+cross-validation;Interactive+Streamlit+dashboard" alt="Typing animation" />
  </a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/scikit--learn-ML-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="scikit-learn" />
  <img src="https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit" />
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="MIT License" />
</p>

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&height=3" alt="divider" />
</p>

## 📌 Table of Contents

1. [Overview](#-overview)
2. [Problem Statement](#-problem-statement)
3. [Why Models Degrade](#-why-models-degrade)
4. [Dataset](#-dataset)
5. [Feature Engineering](#-feature-engineering)
6. [Pipeline Architecture](#-pipeline-architecture)
7. [Models and Selection](#-models-and-selection)
8. [Dashboard](#-dashboard)
9. [Project Structure](#-project-structure)
10. [Getting Started](#-getting-started)
11. [Outputs](#-outputs)
12. [Module Guide](#-module-guide)
13. [Customization](#-customization)
14. [Limitations](#-limitations)
15. [Future Improvements](#-future-improvements)
16. [Tech Stack](#-tech-stack)
17. [Author](#-author)
18. [License](#-license)

---

## 🚀 Overview

Deployed machine learning models rarely fail loudly. They decay quietly as the world changes, the data pipeline slips, inference slows down, or the model simply gets old. This project simulates that situation end to end.

It generates **2,000 synthetic monitoring snapshots**, engineers two interaction features, compares **four classifiers**, selects the best one with **3-fold cross-validated ROC-AUC**, and reports honest scores on a **held-out test set**. Everything is wrapped in a **Streamlit dashboard** where you can enter a snapshot and get a degradation prediction.

> **Important:** The data is synthetic and the project does no live alerting. Scores show how well the models recover simulated patterns, **not real-world performance**.

---

## 🎯 Problem Statement

> Given a snapshot of a deployed model's health signals, predict whether the model is **degraded** (`1`) or **healthy** (`0`).

This is a **binary classification** task. A model that does this well could help a team decide which deployed models to review or retrain first.

---

## 🧠 Why Models Degrade

| Signal | What it means | Why it matters |
|---|---|---|
| **Data drift** | Incoming data no longer looks like training data | Learned patterns stop applying |
| **Missing data** | Upstream pipelines drop or null out values | Predictions are made on incomplete inputs |
| **Latency** | Inference is slower than expected | Often points to infrastructure or payload problems |
| **Model age** | Time since the last retraining | The longer it waits, the more the world moves on |

---

## 📊 Dataset

The dataset is created by `src/generate_data.py` and saved to `data/`.

| Column | Type | Description |
|---|---|---|
| `drift_psi` | float | Population Stability Index, a measure of input drift |
| `missing_rate` | float | Share of missing values in incoming data |
| `latency_ms` | float | Inference latency in milliseconds |
| `days_since_training` | int | Days since the model was last trained |
| `model_degraded` | int (0/1) | **Target.** 1 means degraded |

- **Rows:** 2,000
- **Task:** Binary classification
- **Origin:** Simulated, with degradation patterns built in so the models have something to learn

---

## 🛠️ Feature Engineering

Two interaction features are added in `src/model.py`:

| Feature | Formula | Intuition |
|---|---|---|
| `drift_age` | `drift_psi * days_since_training` | Drift is more dangerous on an older model |
| `latency_missing` | `latency_ms * missing_rate` | Slow responses combined with poor data quality compound the problem |

---

## 🏗️ Pipeline Architecture

```mermaid
flowchart LR
    A[generate_data.py<br/>Synthetic data] --> B[data_loader.py<br/>Load CSV]
    B --> C[model.py<br/>Feature engineering]
    C --> D[Train/test split]
    D --> E[3-fold CV on<br/>4 models]
    E --> F{Best ROC-AUC}
    F --> G[Held-out test<br/>evaluation]
    G --> H[(outputs/<br/>leaderboard, CSV,<br/>charts, model)]
    H --> I[app.py<br/>Streamlit dashboard]
```

**Step by step**

1. **Generate** the synthetic dataset.
2. **Load** it with a small loader function.
3. **Engineer** the two interaction features.
4. **Split** into training and held-out test sets.
5. **Cross-validate** each candidate model on the training data only.
6. **Select** the model with the highest mean ROC-AUC.
7. **Evaluate** the winner once on the test set.
8. **Save** the artifacts and serve them in the dashboard.

---

## 🤖 Models and Selection

| Model | Why it is included |
|---|---|
| **Logistic Regression** | Simple, fast and interpretable baseline |
| **Random Forest** | Strong tree ensemble using bagging |
| **Extra Trees** | Randomized trees, often faster and less variable |
| **Gradient Boosting** | Sequential boosting that corrects earlier errors |

**Selection rule:** the model with the best **3-fold cross-validated ROC-AUC** on the training set is chosen. Using cross-validation for selection and keeping the test set for the final report avoids choosing a model based on test data.

---

## 📈 Dashboard

Launch it with `streamlit run app.py`.

| Section | What you get |
|---|---|
| **Key metrics** | Headline numbers for the best model |
| **Prediction form** | Enter the four signals and get a degraded or healthy prediction |
| **Analytics charts** | Distributions and relationships in the monitoring data |
| **Model comparison** | The leaderboard of all four models |
| **Download** | Results list as a CSV |

---

## 📁 Project Structure

```
MLOps-Monitoring/
├── README.md
├── app.py                  # Streamlit dashboard
├── main.py                 # Train, compare, save outputs
├── requirements.txt
├── LICENSE
├── .gitignore
├── outputs/.gitkeep        # Leaderboard, results CSV, charts, model land here
└── src/
    ├── __init__.py
    ├── generate_data.py    # Creates the synthetic dataset in data/
    ├── data_loader.py      # Loads the dataset
    └── model.py            # Features, training, selection, prediction
```

---

## ⚡ Getting Started

**Requirements:** Python 3.10 or newer.

```bash
# 1. Clone the repository
git clone https://github.com/Divya-techie-cmd/Production-Grade-MLOps-Monitoring-System.git
cd Production-Grade-MLOps-Monitoring-System

# 2. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Generate the synthetic dataset
python -m src.generate_data

# 5. Train, compare and save outputs
python main.py

# 6. Launch the dashboard
streamlit run app.py
```

---

## 📦 Outputs

Running `python main.py` writes these to `outputs/`:

| Artifact | Purpose |
|---|---|
| Leaderboard | Cross-validated and test scores for every model |
| Results CSV | Per-record results, also downloadable from the dashboard |
| Charts | Visual summaries of the data and model performance |
| Best model | The saved model (via `joblib`) used for predictions |

---

## 🧩 Module Guide

<details>
<summary><b>src/generate_data.py</b></summary>

Builds 2,000 synthetic monitoring records with degradation patterns and saves them under `data/`. Run with `python -m src.generate_data`.
</details>

<details>
<summary><b>src/data_loader.py</b></summary>

Loads the generated dataset into a pandas DataFrame for training and the dashboard.
</details>

<details>
<summary><b>src/model.py</b></summary>

Adds the engineered features, defines the four candidate models, runs cross-validated comparison, picks the best, and exposes a prediction function used by the dashboard.
</details>

<details>
<summary><b>main.py</b></summary>

Orchestrates training: loads data, runs the comparison, evaluates on the held-out test set, then saves the leaderboard, results CSV, charts and best model.
</details>

<details>
<summary><b>app.py</b></summary>

The Streamlit dashboard: key metrics, prediction form, analytics charts, model comparison and a CSV download.
</details>

---

## 🎛️ Customization

- **Change dataset size or patterns:** edit the generator in `src/generate_data.py`, then rerun the pipeline.
- **Add a model:** add it to the candidate dictionary in `src/model.py`, and it will join the comparison automatically.
- **Add a feature:** add the new column in the feature engineering step in `src/model.py`.
- **Change the selection metric:** swap the scoring metric in the cross-validation step.

---

## ⚠️ Limitations

- The data is **simulated**, so results do not reflect production systems.
- Predictions are **batch only**. There is no live monitoring or alerting.
- Only **four input signals** are used.
- High scores on synthetic data mostly show that the built-in patterns are learnable.

---

## 🔮 Future Improvements

- [ ] Use real monitoring logs
- [ ] Add alerting and scheduled retraining
- [ ] Add SHAP-based explanations
- [ ] Track experiments with MLflow
- [ ] Containerize with Docker

---

## 🧰 Tech Stack

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white" alt="pandas" />
  <img src="https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white" alt="NumPy" />
  <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white" alt="scikit-learn" />
  <img src="https://img.shields.io/badge/Matplotlib-11557C?style=flat-square" alt="Matplotlib" />
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit" />
  <img src="https://img.shields.io/badge/joblib-555555?style=flat-square" alt="joblib" />
</p>

---

## 👤 Author

**Divytosh Upadhyay**

[![GitHub](https://img.shields.io/badge/GitHub-Divya--techie--cmd-181717?style=for-the-badge&logo=github)](https://github.com/Divya-techie-cmd)

---

## 📄 License

Released under the **MIT License**. See [LICENSE](LICENSE) for details.

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:2c5364,100:0f2027&height=100&section=footer" alt="footer wave" />
</p>

<p align="center"><i>If this project helped you, consider giving it a ⭐</i></p>
