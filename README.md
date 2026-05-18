# 🏏 CricketWinPredict360

A full-stack AI-powered cricket analytics and win prediction platform built using FastAPI, React, Machine Learning, and Databricks.

---

# 🚀 Features

## 📡 Live Match Analytics
- Live score tracking
- Current run rate
- Required run rate
- Ball-by-ball updates
- Match momentum analysis

## 🤖 Win Prediction Engine
- XGBoost machine learning model
- Real-time win probability
- Over-by-over prediction
- Ball-by-ball probability changes

## 📊 Advanced Dashboard
- Interactive charts
- Team comparison
- Batting analytics
- Bowling analytics
- Match summary cards

## 🕘 Historical Match Center
- Recent matches
- Search previous matches
- Replay analytics
- Match detail pages

## 🧠 Data Engineering
- Databricks notebooks
- Data preprocessing
- Feature engineering
- Model training pipeline

---

# 🛠️ Tech Stack

## Frontend
- React.js
- Tailwind CSS
- Recharts
- Axios

## Backend
- FastAPI
- Python
- Pandas
- NumPy

## Machine Learning
- XGBoost
- Scikit-learn

## Data Platform
- Databricks

---

# 📁 Project Structure

```text
CricketWinPredict360/
│
├── backend/
│   ├── app/
│   ├── main.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── notebooks/
│   ├── Cricket_Analytics.ipynb
│
├── datasets/
├── screenshots/
├── .gitignore
├── README.md
└── requirements.txt
```

---

# ⚙️ Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/CricketWinPredict360.git
cd CricketWinPredict360
```

---

# 🔥 Backend Setup

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Environment

### Windows

```bash
venv\Scripts\activate
```

### Mac/Linux

```bash
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run FastAPI Server

```bash
uvicorn app.main:app --reload
```

Backend runs on:

```text
http://127.0.0.1:8000
```

---

# 🎨 Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Frontend runs on:

```text
http://localhost:5173
```

---

# 🤖 Machine Learning Model

The project uses:
- XGBoost Classifier
- Match context features
- Real-time score analysis
- Ball-by-ball prediction updates

### Model Features
- Current score
- Wickets
- Overs
- Run rate
- Required run rate
- Target score
- Match phase

---

# 📓 Databricks Notebooks

The `notebooks/` folder contains:

Notebook for
Dataset preprocessing 
Feature creation 
ML model training 

---

# 📈 Future Improvements

- IPL-specific analytics
- Player performance prediction
- Deep learning models
- Fantasy cricket recommendations
- Real-time API integration
- Mobile responsive dashboard


---

# 👨‍💻 Author

Developed by Jaye

---

# 📄 License

This project is for educational and research purposes.