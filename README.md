# DSCI 510 Final Project  
**Project Name:**Gender Differences in STEM Graduation Rates Across OECD Countries in 2023
**Team member:** Yanyan Zong  (solo project)
**Course:** DSCI 510 – Fall 2025  

---
## Project Overview
This project investigates gender differences in STEM graduation rates across OECD countries using the OECD SDMX REST API (2023 data). The research questions are:
1.	Do male and female students differ in their share of tertiary STEM graduates across OECD countries?
2.	How do gender gaps in STEM graduates vary across countries?
3.	Which fields of study show the largest STEM gender gaps?

The project includes data collection, cleaning, analysis, and visualization.

---

## Setup Instructions
The following steps explain how to:
1. Create a virtual environment
2. Install dependencies
3. Run all scripts

### 1. Create a virtual environment
#### macOS / Linux
python3 -m venv venv
source venv/bin/activate

#### Windows
python -m venv venv
venv\Scripts\activate

### 2. Install dependencies
pip install -r requirements.txt
This installs: requests, pandas, numpy, matplotlib, scipy

### 3. Run all scripts
#### Step 1: Data Collection
Downloads the raw XML data from the OECD REST API.
```bash
python src/get_data.py
```
Output:
```bash
data/raw/oecd_2023_raw.xml
```
#### Step 2: Data Cleaning
Extracts relevant columns (country, field, gender, value).
```bash
python src/clean_data.py
```
Output:
```bash
data/processed/oecd_2023_clean.csv
```
#### Step 3: Statistical Analysis
Computes:
- Mean STEM graduation percentage by gender
- Independent t-test
- Gender gap by country
- Gender gap by field
- Country × field gender gap table
```bash
python src/run_analysis.py
```
Outputs saved in results/:
```bash
mean_by_sex.csv
t_test_results.txt
gap_by_country.csv
gap_by_field.csv
gaps_country_field.csv
```

#### Step 4: Data Visualization
Generates:
- Boxplot: male vs female STEM graduation %
- Bar chart: gender gap by field
- Bar chart: gender gap by country
- Heatmap: country × field gender gap
```bash
python src/visualize_results.py
```
Outputs:
```bash
results/*.png
```

### Project Structure
```
DSCI510_Final/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── results/
│   ├── *.png
│   ├── gap_by_country.csv
│   ├── gap_by_field.csv
│   ├── gaps_country_field.csv
│   ├── mean_by_sex.csv
│   ├── t_test_results.txt
│   └── final_report.pdf
│
├── src/
│   ├── get_data.py
│   ├── clean_data.py
│   ├── run_analysis.py
│   └── visualize_results.py
│
├── requirements.txt
└── README.md
```