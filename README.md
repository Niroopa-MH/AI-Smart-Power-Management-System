# ⚡ AI Smart Power Management System

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML%20Optimizer-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Raspberry Pi](https://img.shields.io/badge/Raspberry%20Pi-IoT%20Ready-A22846?style=for-the-badge&logo=raspberrypi&logoColor=white)

> **Real-time energy monitoring and intelligent appliance automation** powered by **Computer Vision (OpenCV)**, **Machine Learning (`scikit-learn`)**, and **Raspberry Pi GPIO** — complete with a built-in PC simulation mode.

---

## ✨ Key Highlights

- **👁️ Real-Time Occupancy Detection:** Uses OpenCV frame-differencing and contour area analysis to detect room occupancy from a Pi Camera, webcam, or simulated frames.
- **🤖 ML-Driven Power Optimization:** A `RandomForestClassifier` evaluates occupancy, time of day, ambient light (lux), temperature, and current load to recommend `ON`, `ECO`, or `OFF` states.
- **🔌 Automated Relay Control:** Interfaces with `RPi.GPIO` on Raspberry Pi (and automatically falls back to a safe software controller on PC) with built-in cooldown hysteresis to prevent relay flickering.
- **📊 Telemetry & Savings Analytics:** Logs step-by-step power consumption to CSV and generates comparison charts against an always-on baseline.

---

## 🏗️ System Architecture

```mermaid
flowchart LR
    A["Pi Camera / Simulator"] --> B["OpenCV Occupancy Detector"]
    C["Power & Env Sensors"] --> D["RandomForest Power Optimizer"]
    B --> D
    D -->|"ON / ECO / OFF"| E["GPIO Relay Controller (with Cooldown)"]
    E --> F["CSV Telemetry & Matplotlib Chart"]
```

---

## 📁 Project Structure

```text
ai-smart-power-management-system/
├── README.md
├── requirements.txt
├── src/
│   ├── __init__.py
│   ├── sensor_simulator.py     # Synthetic voltage, current, lux, temp & frame generator
│   ├── vision_detector.py      # OpenCV motion & occupancy detection
│   ├── ml_optimizer.py         # scikit-learn RandomForest state predictor
│   ├── device_controller.py    # RPi.GPIO relay controller + PC fallback
│   └── main.py                 # End-to-end simulation & visualization runner
└── tests/
    └── test_power_system.py    # Unit tests for vision, ML, and relay cooldown
```

---

## 🚀 Quickstart

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run in PC Simulation Mode
```bash
python -m src.main --simulate --steps 60
```
Outputs are saved to `outputs/`:
- `outputs/power_telemetry.csv` — Step-by-step sensor, occupancy, and state logs
- `outputs/power_consumption_chart.png` — Managed power vs. always-on baseline

### 3. Run Unit Tests
```bash
python -m unittest discover -s tests -v
```

---

## 🛠️ Tech Stack

| Layer | Technology |
| :--- | :--- |
| **Language** | Python 3.10+ |
| **Computer Vision** | OpenCV (`cv2`), NumPy |
| **Machine Learning** | `scikit-learn` (`RandomForestClassifier`) |
| **Data & Plotting** | Pandas, Matplotlib |
| **Hardware Target** | Raspberry Pi + Pi Camera + Relay Module (`RPi.GPIO`) |

---

## 👩‍💻 Author

**Niroopa M.H.**  
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat-square&logo=linkedin)](https://www.linkedin.com/in/niroopa-mh-33197932b)
[![GitHub](https://img.shields.io/badge/GitHub-Niroopa--MH-181717?style=flat-square&logo=github)](https://github.com/Niroopa-MH)
