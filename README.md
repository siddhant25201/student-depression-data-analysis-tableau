# 📌 Student Depression Analysis (SQL + Python + Tableau)

## 🎯 Project Overview
This project analyzes student mental health data to identify key factors contributing to depression using a complete data analytics pipeline. It combines **SQL for data preparation**, **Python for data cleaning, feature engineering, and EDA**, and **Tableau for interactive visualization**.

The goal is to uncover meaningful insights related to **academic pressure, study habits, sleep patterns, and financial stress**, and present them through an intuitive dashboard.

---

## 🛠️ Tech Stack
- **Programming:** Python (Pandas, NumPy, Matplotlib)
- **Database:** Microsoft SQL Server (SSMS)
- **Visualization:** Tableau
- **Data Processing:** SQL + Python

---

## 🔄 Project Workflow

### 1️⃣ Data Preparation (SQL Server)
- Cleaned and standardized raw dataset
- Normalized categorical variables (e.g., Gender)
- Created derived fields such as **Age Groups**
- Performed aggregations for analysis

---

### 2️⃣ Data Cleaning & Feature Engineering (Python)

#### 🔹 Data Cleaning
- Standardized column names (removed spaces, special characters, lowercase conversion)
- Handled missing values using forward fill
- Removed duplicate records
- Cleaned categorical variables
- Converted **Depression** column into binary format (0/1)

#### 🔹 Feature Engineering
- **Age Groups:**  
  - A1 → 18–24  
  - A2 → 25–30  
  - A3 → 30+  

- **Sleep Score:**  
  - Less than 5 hours → 1  
  - 5–6 hours → 2  
  - 7–8 hours → 3  
  - More than 8 hours → 4  

- **Study Intensity:**  

study_hours × academic_pressure


- **Stress Index:**  

academic_pressure + financial_stress + (5 - study_satisfaction)


#### 🔹 Exploratory Data Analysis (EDA)
- Summary statistics and distributions
- Depression distribution analysis
- Group-based analysis:
- Gender vs Depression
- Age Group vs Depression

#### 🔹 Visualizations
- Age Group vs Depression Rate
- Academic Pressure vs Depression
- Sleep Duration vs Depression
- Study Hours Distribution

#### 🔹 Output
- Processed dataset saved as:

processed_student_depression.csv


---

### 3️⃣ Tableau Dashboard

#### 📊 Features
- Fully **interactive dashboard**
- **Cross-filtering enabled** across all visuals
- User-driven exploration of relationships

#### 📌 Visualizations Included
- Sleep Duration vs Student Count
- Study Hours vs Student Count
- Study Satisfaction Distribution
- Academic Pressure Analysis
- Financial Stress Analysis

---

## 📈 Key Insights
- High **academic pressure** is strongly associated with increased depression
- **Low study satisfaction** significantly impacts mental health
- Both **insufficient and excessive sleep** show negative effects
- **Financial stress** is a major contributing factor
- Study hours alone are not a strong predictor—**balance is critical**

---

## 📷 Dashboard Preview
![Snap_1](https://github.com/user-attachments/assets/381f4cd2-441c-498c-85e6-59d7fb1364f7)

---

## 🚀 How to Run

### 🔹 Python (EDA + Processing)

pip install pandas numpy matplotlib
python analysis.py

🔹 Tableau
Open the Tableau workbook file
Interact with any visualization to filter the dashboard dynamically

## 📷 Python EDA Preview

![Plot_1](https://github.com/user-attachments/assets/2089126e-8e7f-4a5d-be63-1416b46755b2)

![Plot_2](https://github.com/user-attachments/assets/fc1f0975-b886-4dd5-a120-7ceaea49a0f3)

![Plot_3](https://github.com/user-attachments/assets/21a90213-9fc6-4a0d-848b-f47e2e0936c7)

![Plot_4](https://github.com/user-attachments/assets/e8cc1402-e763-4a14-8e41-b24fba5a1e4d)

## 💡 Future Improvements
Build a machine learning model for depression prediction
Deploy dashboard on Tableau Public
Add real-time data pipeline
Perform advanced analytics (correlation heatmaps, clustering)
