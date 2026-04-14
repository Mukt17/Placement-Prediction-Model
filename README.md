# 🎓 Student Placement Prediction System

## 📌 Project Overview

This project is a Machine Learning-based web application that predicts whether a student is likely to be placed or not based on their **CGPA** and **IQ**.

The model is trained using Logistic Regression and deployed using a Streamlit web interface for real-time predictions.

---

## 🚀 Features

* 📊 Predict student placement (Placed / Not Placed)
* 📈 Provides probability of placement
* 🎯 Uses CGPA and IQ as input features
* 🌐 Interactive web interface using Streamlit
* ⚡ Fast and user-friendly prediction system

---

## 🧠 Machine Learning Model

* Algorithm: Logistic Regression
* Type: Binary Classification
* Evaluation Metrics:

  * Accuracy
  * Confusion Matrix
  * Classification Report
  * ROC Curve

---

## 📂 Project Structure

```
placement-predictor/
│
├── app.py
├── placement_model.pkl
├── scaler.pkl
├── requirements.txt
├── README.md
└── data/
    └── placement-dataset.csv
```

---

## 🛠️ Tech Stack

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit

---

## ▶️ How to Run the Project

1. Clone the repository:

```
git clone https://github.com/your-username/placement-predictor.git
```

2. Navigate to project folder:

```
cd placement-predictor
```

3. Install dependencies:

```
pip install -r requirements.txt
```

4. Run the application:

```
streamlit run app.py
```

---

## 📊 Input Features

* CGPA (Cumulative Grade Point Average)
* IQ (Intelligence Quotient)

---

## 🎯 Output

* Placement Prediction (Placed / Not Placed)
* Placement Probability (in percentage)
---

## 🧠 Key Learnings

* Data preprocessing and cleaning
* Feature scaling using StandardScaler
* Logistic Regression implementation
* Model evaluation techniques
* Building ML web apps using Streamlit

---

## 📌 Author

**Mukt Patel**

---

