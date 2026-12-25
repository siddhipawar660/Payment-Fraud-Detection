# 💳 Online Payment Fraud Detection System

## 📌 Project Overview

The **Online Payment Fraud Detection System** is a Machine Learning-based web application designed to identify fraudulent online payment transactions.

The system analyzes transaction details using a trained Machine Learning model and predicts whether a transaction is **Fraudulent or Legitimate**. It helps improve online payment security by detecting suspicious transactions.

## 🎯 Objectives

- To detect fraudulent online payment transactions.
- To classify transactions as Fraud or Legitimate.
- To implement Machine Learning for fraud prediction.
- To provide a secure user login and registration system.
- To maintain transaction history.
- To display transaction analysis through a dashboard.

## 🚀 Features

- **User Registration:** New users can create an account.
- **User Login:** Secure login authentication.
- **Dashboard:** Displays transaction information and statistics.
- **Fraud Detection:** Predicts suspicious transactions using Machine Learning.
- **Transaction History:** Stores and displays previous transactions.
- **Analysis Page:** Provides transaction analysis and prediction results.
- **Database Integration:** Stores user and transaction details.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend Development |
| Flask | Web Framework |
| HTML5 | Frontend Structure |
| CSS3 | Website Styling |
| JavaScript | Frontend Functionality |
| Machine Learning | Fraud Detection |
| Scikit-learn | Model Training |
| Pandas | Data Processing |
| NumPy | Numerical Operations |
| PostgreSQL | Database Management |
| Joblib | Model Saving and Loading |

## 🧠 Machine Learning

The project uses a trained Machine Learning classification model to identify potentially fraudulent transactions.

The model analyzes transaction-related information and generates a prediction.

**Prediction Results:**
- Legitimate Transaction
- Fraudulent Transaction

## 📂 Project Structure

```text
Online-Payment-Fraud-Detection/
│
├── app.py
├── database.py
├── train_model.py
├── requirements.txt
│
├── models/
│   └── fraud_model.pkl
│
├── templates/
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── index.html
│   ├── history.html
│   └── analysis.html
│
├── static/
│   └── style.css
│
└── README.md
```

*Note: Adjust the file structure according to your actual project.*

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/USERNAME/Online-Payment-Fraud-Detection.git
```

### 2. Open Project Folder

```bash
cd Online-Payment-Fraud-Detection
```

### 3. Create Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\activate
```

### 5. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 6. Train the Machine Learning Model

```bash
python train_model.py
```

### 7. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## 🔄 Working Process

1. User opens the application.
2. User logs in or creates a new account.
3. User accesses the dashboard.
4. User enters online payment transaction details.
5. The Machine Learning model analyzes the transaction.
6. The system predicts whether the transaction is fraudulent or legitimate.
7. Transaction details and prediction results are stored in the database.
8. Users can view transaction history and analysis.

## 🔐 Security

- User authentication.
- Password hashing.
- Database integration.
- Transaction record management.

## 🔮 Future Enhancements

- Improve prediction accuracy using larger datasets.
- Implement advanced Machine Learning algorithms.
- Add real-time fraud detection.
- Generate detailed fraud analysis reports.
- Improve dashboard visualizations.
- Deploy the application on a cloud platform.

## 👩‍💻 Developer

**Project Name:** Online Payment Fraud Detection System

**Domain:** Machine Learning / Artificial Intelligence

**Project Type:** Final Year Academic Project

## 📜 License

This project is developed for educational and academic purposes.

---

⭐ If you find this project useful, consider giving it a star!
