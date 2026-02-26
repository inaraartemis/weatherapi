# LunaOS — Real-Time Weather Intelligence Platform 🌙

**LunaOS** is a premium, end-to-end weather analytics platform designed to demonstrate modern data engineering, MLOps, and full-stack development. It automates the entire lifecycle of weather data—from live ingestion and structured persistence to predictive modeling and real-time visualization.

Developed by **Arpita Mahapatra**.

---

## 🚀 Key Features

- **Global Sensor Mesh**: Interactive global explorer integrated with Leaflet.js for coordinate-aware atmospheric polling.
- **ML Predictive Core**: A scikit-learn LinearRegression model that forecasts thermal variations based on real-time wind and humidity signals.
- **Automated Data Fabric**: A robust Python ETL pipeline that manages high-precision data extraction, cleaning, and SQLite persistence.
- **Deep Analytics Hub**: A high-performance Glassmorphism dashboard featuring live Chart.js trajectories and KPI monitoring.
- **Conversational Intelligence**: Integrated AI assistant (**LunaBot**) providing architectural insights and pipeline status on demand.

---

## 🛠️ Tech Stack

### Backend & ML
- ![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) **Core Engine**
- ![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi) **High-Concurrency API**
- ![Scikit-Learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white) **Predictive Modeling**
- ![SQLite](https://img.shields.io/badge/SQLite-07405E?style=for-the-badge&logo=sqlite&logoColor=white) **Temporal Storage**

### Frontend
- ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black) **Interactive Logic**
- ![Leaflet](https://img.shields.io/badge/Leaflet-199900?style=for-the-badge&logo=Leaflet&logoColor=white) **Geospatial Mapping**
- ![Chart.js](https://img.shields.io/badge/Chart.js-FF6384?style=for-the-badge&logo=chartdotjs&logoColor=white) **Data Viz**
- **Glassmorphism UI** (Vanilla CSS)

---

## 📐 Architecture

LunaOS follows a clean, modular architecture:

1. **Extract**: Ingests raw telemetry from global weather stations via WeatherAPI.
2. **Transform**: Normalises and cleans atmospheric vectors for consistency.
3. **Load**: Persists structured records into the temporal SQLite database.
4. **Train**: Continuously refines the ML regression model using historical signals.
5. **Serve**: FastAPI endpoints provide RESTful access to live telemetry and ML predictions.

---

## 🏁 Getting Started

### 1. Prerequisites
Ensure you have Python 3.8+ installed.

### 2. Installation
```bash
# Clone the repository
git clone https://github.com/inaraartemis/weatherapi.git
cd weatherapi

# Install dependencies
pip install -r requirements.txt
```

### 3. Run the Pipeline
Collect live data and train the predictive model:
```bash
python pipeline.py
```

### 4. Launch the Platform
Start the FastAPI server:
```bash
uvicorn app:app --reload
```
Open **[http://127.0.0.1:8000](http://127.0.0.1:8000)** to explore LunaOS.

---

## 👩‍💻 Developed By
**Arpita Mahapatra**  
*Data Engineer & ML Systems Enthusiast*

*"Turning environmental signals into actionable intelligence."*
