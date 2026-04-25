# 🚦 Traffic Accident Analysis Dashboard

## 📌 Project Overview

This project analyzes traffic accident data to identify patterns based on **time of day, weather conditions, and road features**.
It also visualizes **accident hotspots** and contributing factors using **Python (EDA)** and **Power BI (Dashboard)**.

---

## 📂 Dataset

Due to GitHub file size limitations, the dataset is not included in this repository.

👉 Download from Kaggle:
https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents

* Dataset: **US Accidents (2016–2023)**
* Size: ~7.7 million records

---

## 🎯 Objectives

* Analyze accident patterns based on **time (hour, day)**
* Study impact of **weather conditions**
* Identify risks from **junctions, traffic signals, crossings**
* Explore relationship between **visibility and severity**
* Visualize **geographical accident hotspots**

---

## 🐍 Python Analysis

### 🔧 Tools Used

* Pandas
* NumPy
* Matplotlib
* Seaborn
* Folium

### 📊 Key Tasks

* Data cleaning & preprocessing
* Handling datetime format issues
* Feature engineering (Hour, Day)
* Visualization of:

  * Accidents by hour
  * Weather conditions
  * Road conditions
  * Visibility vs severity
* Heatmap generation for accident hotspots

### ▶️ How to Run

```bash
pip install pandas numpy matplotlib seaborn folium
python task5.py
```

---

## 📊 Power BI Dashboard

### 📈 Visualizations

* 🌍 Accident Hotspots (Map)
* ⏰ Accidents by Hour
* 🌧️ Weather Impact
* 🌙 Day vs Night Analysis
* 🛣️ Road Conditions Impact
* 👁️ Visibility vs Severity

### 🎛️ Features

* Interactive filters (Weather, Hour, Day)
* Clean horizontal dashboard layout
 
---

## 📷 Dashboard Preview

![Dashboard](Screenshot/PowerBi/Screenshot%202026-04-25%20211356.png)

---

## 💡 Key Insights

* Peak accidents occur during **rush hours**
* **Rain and fog** increase accident risk
* **Low visibility** leads to higher severity
* **Junctions and traffic signals** are high-risk areas
* Hotspots are concentrated in **urban regions**

---

## 🛠️ Technologies Used

* Python
* Power BI
* Data Analysis
* Data Visualization

---

## 📁 Project Structure

```bash
├── task5.py
├── accident_hotspots.html
├── dashboard.pbix
├── README.md
```

---


## 👨‍💻 Author

**Shubham Hadkar**

---

## ⭐ Acknowledgement

Dataset provided by Kaggle community.
