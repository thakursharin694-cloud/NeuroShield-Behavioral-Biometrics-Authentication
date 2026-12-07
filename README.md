# 🛡️ NeuroShield – Behavioral Biometrics Authentication

### AI-Powered Continuous Authentication Through Behavioral Biometrics

NeuroShield is an AI-powered behavioral biometrics authentication system designed to enhance digital security by analyzing users' unique interaction patterns, including **keystroke dynamics and mouse movements**.

Unlike traditional authentication systems that primarily rely on passwords, NeuroShield explores behavioral patterns to assess whether ongoing user activity matches expected interaction characteristics.

---

## 🚀 Project Overview

NeuroShield uses behavioral data to extract meaningful interaction features and evaluate authentication risk through a machine learning model.

The system collects mouse and keyboard events, processes them into behavioral features, and passes the extracted data to a trained model for risk evaluation.

### 🎯 Key Features

- **Behavioral Biometrics:** Analyzes keyboard and mouse interaction patterns.
- **Keystroke Dynamics:** Extracts typing-related timing characteristics.
- **Mouse Movement Analysis:** Evaluates mouse movement distance and speed.
- **Feature Extraction:** Processes raw interaction events into structured numerical features.
- **ML-Based Risk Evaluation:** Uses a trained machine learning model to calculate behavioral risk.
- **FastAPI Backend:** Provides REST API endpoints for event collection and prediction.
- **Continuous Authentication Concept:** Supports ongoing behavioral assessment rather than relying exclusively on initial login.

---

## 🧠 How It Works

NeuroShield follows a simple behavioral authentication pipeline:

1. **Event Collection:** Captures keyboard and mouse interaction events.
2. **Data Processing:** Organizes the collected behavioral events.
3. **Feature Extraction:** Calculates behavioral metrics such as:
   - Average mouse movement distance
   - Average mouse movement speed
   - Mouse event count
   - Average key dwell time
   - Average key flight time
   - Keyboard event count
4. **Machine Learning Analysis:** Passes extracted features to a trained ML model.
5. **Risk Evaluation:** Generates a behavioral risk score.
6. **Authentication Decision:** Evaluates the risk score against the configured decision threshold.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend API development |
| Pandas | Data processing and feature extraction |
| Joblib | Machine learning model loading |
| Scikit-learn | Machine learning model compatibility |
| JSON | Behavioral event storage and data exchange |

---

## 📂 Project Structure

```text
NeuroShield-Behavioral-Biometrics-Authentication/
│
├── main.py              # FastAPI backend and prediction endpoints
├── feature.py           # Behavioral feature extraction
├── events.json          # Collected behavioral events
├── events_backup.json   # Backup event data
├── LICENSE              # MIT License
└── README.md            # Project documentation
```

**Note:** The application currently expects a trained model at `../ML/model.pkl`. This model file must be available at the expected location before running the backend.

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/thakursharin694-cloud/NeuroShield-Behavioral-Biometrics-Authentication.git
```

### 2. Navigate to the Project Directory

```bash
cd NeuroShield-Behavioral-Biometrics-Authentication
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install fastapi uvicorn pandas joblib scikit-learn
```

### 5. Configure the ML Model

Place the trained `model.pkl` file at the expected location:

```text
../ML/model.pkl
```

### 6. Run the Application

```bash
uvicorn main:app --reload
```

The backend will start locally at:

```text
http://127.0.0.1:8000
```

---

## 🔌 API Endpoints

NeuroShield provides the following API endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Checks whether the backend is running |
| GET | `/health` | Returns backend health status |
| POST | `/log-event` | Receives and stores behavioral events |
| POST | `/predict` | Evaluates behavioral events and returns a risk score |

### API Documentation

FastAPI automatically provides interactive API documentation.

After starting the application, visit:

```text
http://127.0.0.1:8000/docs
```

---

## 🔐 Security & Privacy

NeuroShield explores behavioral biometrics as an additional authentication signal.

Important considerations:

- Behavioral data should be collected with appropriate user consent.
- Sensitive interaction data should be handled securely.
- Production deployments should use restricted API access and properly configured CORS.
- Model predictions should be evaluated before being used for security-critical decisions.

**Disclaimer:** NeuroShield is a development project and should not be considered a fully validated production authentication solution.

---

## 🔮 Future Enhancements

Potential improvements include:

- Real-time behavioral monitoring.
- Improved anomaly detection.
- Adaptive authentication mechanisms.
- Enhanced behavioral pattern analysis.
- Secure user profile management.
- Improved model training and evaluation.
- A dedicated user interface and analytics dashboard.

---

## 👨‍💻 Developer

**Sharin Thakur**

GitHub: [@thakursharin694-cloud](https://github.com/thakursharin694-cloud)

Project: [NeuroShield – Behavioral Biometrics Authentication](https://github.com/thakursharin694-cloud/NeuroShield-Behavioral-Biometrics-Authentication)

---

## 📄 License

This project is licensed under the **MIT License**. See the `LICENSE` file for details.

---

### ⭐ Support

If you find this project interesting, consider giving the repository a star!

**Building smarter authentication through behavioral intelligence.**
