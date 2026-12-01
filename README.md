# 🔥 AGNI — Automated Generalized Nexus for Intelligence

### From Raw Data to Reliable Intelligence.

AGNI is an interactive Data Intelligence Platform built with Python and Streamlit. It helps users upload datasets, inspect data quality, identify data issues, clean datasets, and explore patterns through exploratory data analysis and visualizations.

The project aims to simplify the initial stages of the data analysis workflow by bringing essential data inspection, cleaning, and analytical capabilities into one platform.

---
## 🚀 Live Demo

Try AGNI here: https://agni-data-intelligence.streamlit.app/

---

## 🚀 Features

### 1. Dataset Upload
- Upload CSV and Excel datasets.
- Preview uploaded data.
- Automatically inspect dataset dimensions.

### 2. Dataset Overview
- Total number of rows and columns.
- Duplicate row detection.
- Missing value count.
- Dataset memory usage.

### 3. Data Quality Analysis
- Column-wise missing value analysis.
- Missing value percentages.
- Unique value counts.
- Data type inspection.
- Missing-value visualization.

### 4. Data Cleaning
- Identify common data quality issues.
- Apply available cleaning strategies.
- Compare dataset statistics before and after cleaning.
- Preview and download the cleaned dataset.

### 5. Exploratory Data Analysis (EDA)
- Descriptive statistics.
- Numerical distribution analysis.
- Outlier detection.
- Categorical data analysis.
- Date and time analysis.
- Correlation analysis.

### 6. Interactive Visualizations
- Numerical distribution charts.
- Categorical frequency charts.
- Missing-value visualizations.
- Time-series visualizations.
- Correlation visualizations.

---

## 🛠️ Technology Stack

| Technology   | Usage                     |
|--------------|---------------------------|
| Python       | Core programming language |
| Streamlit    | Web application framework |
| Pandas       | Data manipulation         |
| NumPy        | Numerical computation     |
| Matplotlib   | Data visualization        |
| Seaborn      | Statistical visualization |
| OpenPyXL     | Excel file handling       |
| Git & GitHub | Version control           |

---

## 📁 Project Structure

```text
AGNI/
│
├── data/
│
├── src/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---
## 📸 Application Preview

### Dashboard
![AGNI Dashboard](screenshots/dashboard.png)

### Data Quality Analysis
![Data Quality](screenshots/data-quality.png)

### Data Cleaning
![Data Cleaning](screenshots/data-cleaning.png)

### Exploratory Data Analysis
![EDA](screenshots/eda.png)

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.11 or later
- Git
- pip

### 1. Clone the repository

```bash
git clone https://github.com/dhrubgupta/AGNI.git
cd AGNI

### 2. Navigate to the project directory

```bash
cd AGNI
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

**macOS / Linux:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run AGNI

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 📊 How to Use

1. Launch the AGNI application.
2. Upload a CSV or Excel dataset through the sidebar.
3. Explore the dataset overview.
4. Inspect data quality and identify missing values or duplicates.
5. Apply available data-cleaning operations.
6. Explore the dataset using the EDA features.
7. Download the prepared dataset.

---

## 🧪 Testing

AGNI was tested using:
- A mixed dataset containing numerical and categorical columns, missing values, and duplicate records.
- A numerical-only dataset.
- A categorical-only dataset.

The application was also tested for dataset cleaning and cleaned-file downloading.

---

## 🎯 Project Objective

The objective of AGNI is to create an accessible data intelligence platform that brings dataset inspection, data quality assessment, cleaning, and exploratory analysis together in a single interactive application.

---

## 🔮 Future Improvements

Potential future enhancements include:

- Advanced data-cleaning strategies.
- Automated feature engineering.
- Machine learning integration.
- Predictive analytics.
- AI-assisted data insights.
- Expanded dataset profiling.

---

## 👨‍💻 Contributors

## 👨‍💻 Contributors

| Name        | GitHub                                                |
|-------------|-------------------------------------------------------|
| Dhrub Gupta | [dhrubgupta](https://github.com/dhrubgupta)           |
| Mona Kumari | [@monakumari7987](https://github.com/monakumari7987)  |
| Diya Singh  | [@diyaparihar28](https://github.com/diyaparihar28)    |
| Neha Patel  | [@np224465-rgb](https://github.com/np224465-rgb) |
---

## 📄 License

This project is developed for educational and portfolio purposes.