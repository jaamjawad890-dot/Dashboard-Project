# 🌐 Global Crime Statistics Dashboard

**Course:** Exploratory Data Analysis  
**Instructor:** Ali Hassan Sherazi  
**Submission Date:** 05-June-2026

---

## 📁 Project Structure

```
dashboard_project/
├── data/
│   ├── data_cts_intentional_homicide.xlsx
│   ├── data_cts_corruption_and_economic_crime.xlsx
│   └── data_cts_violent_and_sexual_crime.xlsx
├── app.py          ← Main Streamlit dashboard
├── charts.py       ← All 10 chart functions
├── filters.py      ← Data loading & filtering logic
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Running

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the dashboard
```bash
streamlit run app.py
```

The dashboard will open at **http://localhost:8501**

---

## 📊 Charts Included (all 10 required)

| # | Chart Type   | Insight                                      |
|---|--------------|----------------------------------------------|
| 1 | Pie Chart    | Regional share of crime                      |
| 2 | Histogram    | Distribution of crime count values           |
| 3 | Line Chart   | Crime trends over time by region             |
| 4 | Bar Chart    | Top 15 countries by total crime count        |
| 5 | Scatter Plot | Year vs total count by region                |
| 6 | Box Plot     | Crime value spread and outliers by region    |
| 7 | Heatmap      | Region × Decade crime intensity matrix       |
| 8 | Area Chart   | Stacked cumulative trends over time          |
| 9 | Count Plot   | Number of records per region                 |
|10 | Violin Plot  | Probability density of crime values by region|

---

## 🎛️ Filters

- **Dataset Selector** — Switch between Homicide, Corruption, and Violent/Sexual crime data
- **Year Range Slider** — Filter records by year
- **Region Multi-select** — Select one or more global regions
- **Crime Category Multi-select** — Filter by specific crime types
- **Unit of Measurement** — Counts vs Rate per 100,000 population
- **Numerical Value Range Slider** — Filter by value magnitude
- **Text Search** — Filter by country, indicator, or category keyword
- **Reset Button** — Clear all filters back to default

> All charts update dynamically when any filter changes.

---

## 💡 Key Insights

- **Americas and Asia** consistently account for the largest share of intentional homicides globally.
- **Corruption offences** are most heavily reported in Europe and the Americas, peaking in the 2010s.
- **Violent and sexual crime** records show a rising trend in reporting from 2010 onwards — likely reflecting improved data collection.
- **Outlier countries** (visible in box/violin plots) have exceptionally high crime counts, driven by population size and reporting completeness.
- The **heatmap** confirms Africa has had rising crime counts across decades, while Oceania remains the lowest.

---

## 📚 Data Source

United Nations Office on Drugs and Crime (UNODC) — Crime Trends Survey (CTS)  
https://www.unodc.org/unodc/en/data-and-analysis/dataportal.html
