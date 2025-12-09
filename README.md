# 🚢 Smart Vessel AI: IoT Monitoring & Diagnostics

## 📝 Overview
An **Applied AI** dashboard designed for the maritime industry (IoT/Satellite). 
It monitors real-time vessel telemetry (Engine Temp, RPM, Pressure) and uses **Generative AI (LLMs)** to detect anomalies and generate instant root-cause analysis reports for the crew.

## 🚀 Key Features
* **Real-time Telemetry:** Simulates sensor data streams from vessel engines.
* **Geolocation Tracking:** Live map visualization using simulated GPS data.
* **AI Diagnostics:** * Detects critical anomalies (e.g., Overheating).
    * Generates structured incident reports (Cause, Action, Confidence Score).
    * *Note: Current demo uses a Mock AI Engine for cost-free simulation, but is "OpenAI-API Ready".*
* **Enterprise UI:** Dark mode dashboard with KPIs and Alerting system.

## 🛠️ Tech Stack
* **Python** (Core Logic)
* **Streamlit** (Frontend Dashboard)
* **Pandas/NumPy** (Data Processing)
* **OpenAI API** (Integration ready for LLM analysis)

## 📸 Screenshots
*(Εδώ θα βάλεις τα screenshots που έβγαλες)*

## 📦 How to Run
1.  Clone the repository.
2.  Install dependencies: `pip install -r requirements.txt`
3.  Run the app: `streamlit run app.py`