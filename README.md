# 🏙️ Smart City Edge-to-Cloud Telemetry Pipeline

![Architecture](https://img.shields.io/badge/Architecture-Edge_to_Cloud-blue)
![Status](https://img.shields.io/badge/Status-Production_Ready-success)
![License](https://img.shields.io/badge/License-MIT-green)

An industrial-grade, full-stack IoT telemetry pipeline designed to simulate, ingest, decode, and visualize multi-disciplinary smart city data in real-time. 

This architecture integrates **Environmental sensors, Zhaga-compliant smart lighting nodes, and AI-driven computer vision cameras** into a single, cohesive data stream, demonstrating a first-principles approach to distributed systems, payload sterilization, and time-series data visualization.

---

> **⚠️ Disclaimer:** This repository serves strictly as a sanitized, white-labeled prototype for portfolio demonstration. The core architecture reflects a much larger, proprietary smart infrastructure project developed under institutional/commercial constraints. While the original source code and live network data remain closed-source, this mock-up effectively demonstrates the technical pipeline, system integration, and engineering capabilities applied in the actual deployment.

--- 

## 🏗️ System Architecture

The pipeline is built on a highly decoupled microservices architecture, ensuring scalability and fault tolerance at every node.

`[Edge Devices] -> [MQTT Broker] -> [Node-RED] -> [InfluxDB] -> [Grafana]`

1. **Edge Simulation (Python):** A multi-threaded simulation engine that generates highly realistic, randomized data for Meteo Stations, Zhaga Lighting Nodes, and AI Vision Cameras. To mimic industrial protocols, payloads are encoded in **Base64** before transmission.
2. **Message Broker (Eclipse Mosquitto):** Handles high-throughput MQTT publish/subscribe messaging.
3. **Data Parsing & Routing (Node-RED):** Acts as the central nervous system. It intercepts the Base64 payloads, decodes them, sterilizes the data (removing localized tags for white-labeling), and dynamically routes the fields into an InfluxDB 1.x compliant array structure.
4. **Time-Series Storage (InfluxDB):** Stores the decoded telemetry data with high-write efficiency, utilizing tags (`device_id`) for rapid querying.
5. **Visual Intelligence (Grafana):** A comprehensive, auto-refreshing dashboard providing operational awareness. Separates AI camera insights (people/vehicle count), energy consumption (voltage/wattage), and environmental metrics.

---

## ⚙️ Core Components & Tech Stack

*   **Language:** Python 3.x (paho-mqtt)
*   **IoT Flow Based Programming:** Node-RED
*   **Database:** InfluxDB 1.x (InfluxQL)
*   **Visualization:** Grafana
*   **Containerization:** Docker & Docker Compose

---

## 🚀 Quick Start / Deployment

### 1. Spin up the Infrastructure
Ensure Docker is running on your machine. Start the core services (Node-RED, InfluxDB, Grafana, Mosquitto) using the provided `docker-compose.yml`:
```bash
docker-compose up -d
```

### 2. Initialize the Database
Create the core database for telemetry data by accessing the InfluxDB container:
```bash
docker exec -it iot_database influx -execute "CREATE DATABASE sensor_data"
```

### 3. Ignite the Edge Node Simulator
Run the Python script to start pumping encrypted Base64 payloads to the MQTT broker:
```bash
python mock_sensor.py
```

### 4. Import the Visualization 
*   Navigate to Grafana at `http://localhost:3000`
*   Import the provided `dashboard_export.json` file.
*   Watch the smart city data come to life in real-time.

---

## 📸 System Previews

Below are live captures from the Grafana dashboard once the telemetry pipeline is fully operational.

*(Note: Create an `assets` folder in your repository and place your screenshots there to render these images.)*

### Central Dashboard & Environmental Metrics
![Environmental Dashboard](assets/system1.png)

### AI Vision & Zhaga Smart Lighting Nodes
![Vision and Energy Dashboard](assets/system2.png)

---

## 🧠 Engineering Philosophy & Vision

This project was engineered to solve the "data silo" problem inherent in modern urban infrastructure. By routing computer vision metrics, analog electrical usage, and environmental data through a unified pipeline, it lays the groundwork for advanced automation, anomaly detection, and smart resource allocation. Built as an open-source foundational layer for future innovations in predictive maintenance and AI integration.