# Minor Project: COVID-19 Patient Data Analysis

This project is a Python-based exploratory data analysis (EDA) of COVID-19 patient records. It processes patient metrics (such as demographic distribution, infection pathways, recovery times, and contact exposure risk) and outputs visualizations.

---

## 📈 Analysis Features
The script processes a `patient.csv` file and performs:
* **Missing Value Analysis**: Scans fields for missing records.
* **Demographics**: Evaluates gender distribution and patient age mapping.
* **Geographical Distribution**: Computes top affected countries and regions.
* **Epidemiology**: Outlines the primary infection sources/reasons.
* **Recovery Time Analysis**: Calculates days elapsed between confirmation and release dates (calculating average recovery time).
* **Correlation Mapping**: Generates a heatmap showing correlations between age, contact exposure, and recovery days.

---

## ⚙️ Setup and Installation

### 1. Requirements
Install the required data science libraries:
```bash
pip install pandas matplotlib seaborn
```

### 2. Run the Analysis
Place your `patient.csv` file in the project folder and run the script:
```bash
python covid19_analysis.py
```
The console will display dataset summaries, and the generated figures will be saved as PNG images inside the `plots/` directory.
