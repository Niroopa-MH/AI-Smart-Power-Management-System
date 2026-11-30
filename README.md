# AI Smart Power Management System

An AI/ML-powered smart energy monitoring and automated device control system built with **Python**, **OpenCV**, **scikit-learn**, and **Raspberry Pi** (with a built-in PC simulation mode so you can run and test everything without physical hardware).

## Features
- **Real-Time Occupancy & Motion Detection (OpenCV):** Detects room occupancy using background subtraction and contour analysis from a Pi Camera, webcam, or simulated video frames.
- **Sensor & Energy Monitoring:** Tracks voltage, current, power (W), and cumulative energy consumption (kWh).
- **ML-Based Power Optimization (`scikit-learn`):** Uses a `RandomForestClassifier` trained on occupancy, ambient light, temperature, and time-of-day features to recommend optimal device states (`ON`, `ECO`, `OFF`).
- **Automated Device Control:** Controls relays via `RPi.GPIO` on Raspberry Pi, or safely simulates relay switching with cooldown/hysteresis logic on any PC.
- **Reporting & Visualization:** Logs telemetry to CSV and generates energy savings charts with `matplotlib`.

## Project Structure
```text
ai-smart-power-management-system/
├── README.md
├── requirements.txt
├── src/
│   ├── __init__.py
│   ├── sensor_simulator.py
│   ├── vision_detector.py
│   ├── ml_optimizer.py
│   ├── device_controller.py
│   └── main.py
└── tests/
    └── test_power_system.py
```

## Setup & Usage
```bash
pip install -r requirements.txt
python -m src.main --simulate --steps 60
```

Run tests:
```bash
python -m unittest discover -s tests -v
```
