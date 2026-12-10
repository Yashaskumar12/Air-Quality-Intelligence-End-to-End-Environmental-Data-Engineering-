# Air Quality Intelligence: End-to-End Environmental Data Engineering & Interactive AQI Visualization Across Indian Cities

An end-to-end environmental data engineering, exploratory analytics, and interactive business intelligence project analyzing multi-year daily air quality telemetry across **26 Indian cities** (**21 States/Union Territories**) from **January 2015 to July 2020**.

> **Academic Context:** Course `23CT4706 - Introduction to Data Visualization` | Department of Computer Science & Technology, School of Engineering, Dayananda Sagar University  
> **Author:** E. Yashas Kumar (`ENG23CT0002`) | **Supervisor:** Mr. Sayed Faizan Qaser, Assistant Professor

---

## Key Highlights & Verified Metrics

- **Telemetry Audit (`Dataset/city_day.csv`):** Audited **29,531** raw daily records; excluded **4,681** rows (`15.85%`) missing target `AQI`, retaining **24,850** validated records enriched to **33 columns** (`Cleaned_Data/cleaned_air_quality.csv`) with **0** duplicate rows.
- **Strict Non-Zero Cleaning Policy:** Missing pollutant sensor readings (e.g., `PM10`: `37.72%`, `NH3`: `34.97%`, `Xylene`: `61.32%`) are strictly preserved as `NaN` rather than filled with `0`, preventing artificial downward exposure bias while keeping unit distinctions explicit (`CO` in `mg/m³`, particulate and gaseous pollutants in `µg/m³`).
- **National Baselines (All 24,850 Validated Records):**
  - **National Mean AQI:** `166.5` (Moderate band) | **Min / Peak AQI:** `13` / `2,049`
  - **Poor or Worse Days (`AQI > 200`):** `6,456` days (`26.0%`)
  - **Top 5 Hotspots (Mean AQI):** Ahmedabad (`452.1`), Delhi (`259.5`), Patna (`240.8`), Gurugram (`225.1`), Lucknow (`218.0`)
  - **Top 5 Cleanest Cities (Mean AQI):** Aizawl (`34.8`), Shillong (`53.8`), Coimbatore (`73.0`), Thiruvananthapuram (`75.9`), Ernakulam (`92.4`)
- **IMD Seasonal Cyclicity & Monsoon Washout:** Winter (`220.6`) and Post-Monsoon (`215.5`) spike sharply compared to Summer (`147.7`) and Monsoon (`115.6`), demonstrating a **47.6% monsoon washout reduction** from winter to monsoon.
- **Pollutant Correlations & Regression:** `PM10` (`r = 0.803`), `CO` (`r = 0.683`), and `PM2.5` (`r = 0.659`) correlate most strongly with AQI; OLS fit on all `24,172` valid `PM2.5`–`AQI` pairs yields `AQI = 1.48 × PM2.5 + 67.5`. *(Note: Under CPCB rules, `AQI = max(I_i)`, so correlation reflects sub-index dominance rather than sole toxicological causation.)*

---

## Interactive Dashboard Views (Streamlit)

| Core Dashboard (Power BI View) | Geospatial Map & Hotspots |
| :---: | :---: |
| ![Core Dashboard](Screenshots/dashboard_01_core_view.png) | ![Geospatial Map](Screenshots/dashboard_02_geospatial_map.png) |

| Pollutants & Correlation Analysis | Seasonal & Historical Trends |
| :---: | :---: |
| ![Pollutants & Correlation](Screenshots/dashboard_03_pollutants_correlation.png) | ![Seasonal Trends](Screenshots/dashboard_04_seasonal_trends.png) |

---

## Repository Structure

```text
├── Dataset/
│   └── city_day.csv                         # Raw CPCB daily telemetry (29,531 rows, 16 cols)
├── Cleaned_Data/
│   └── cleaned_air_quality.csv              # Validated & enriched dataset (24,850 rows, 33 cols)
├── Python/
│   ├── data_cleaning_eda.py                 # Ingestion, non-zero cleaning, IMD/geo enrichment & stats
│   ├── generate_visualizations.py           # Generates 10 publication-grade PNG charts
│   ├── build_notebook.py                    # Programmatic Jupyter notebook builder
│   └── air_quality_analysis.ipynb           # Interactive EDA notebook
├── Dashboard/
│   ├── app.py                               # 4-tab interactive Streamlit dashboard
│   ├── DAX_Measures.dax                     # Power BI DAX KPI, advisory & ratio measures
│   ├── AQI_Theme.json                       # Official CPCB 6-tier hex color palette theme
│   ├── AirQuality_DataSource.pbids          # Power BI Desktop data-source connector
│   └── PowerBI_Step_By_Step_Guide.md        # Step-by-step Power BI build guide
├── Screenshots/
│   ├── 01_aqi_kpi_summary.png ... 10_india_aqi_geo_map.png
│   └── dashboard_01_core_view.png ... dashboard_04_seasonal_trends.png
├── Documentation/
│   ├── Project_Report.md / .html            # Full technical project report
│   ├── Faculty_Presentation_Deck.md / .pdf  # 50% interim review slides (post-2023 literature)
│   └── generate_deck_pdf.py                 # ReportLab PDF deck generator
├── run_dashboard.bat                        # Windows one-click Streamlit launcher
└── .gitignore
```

---

## Quick Start & Commands

### 1. Prerequisites
```powershell
python -m pip install pandas numpy matplotlib seaborn streamlit
```

### 2. Run the Full Data Engineering & Visualization Pipeline
```powershell
# Step 1: Audit raw data, clean without zero-imputation, and export Cleaned_Data/cleaned_air_quality.csv
python Python/data_cleaning_eda.py

# Step 2: Generate all 10 static charts into Screenshots/
python Python/generate_visualizations.py
```

### 3. Launch the Interactive Web Dashboard
```powershell
python -m streamlit run Dashboard/app.py
```
Or on Windows, double-click `run_dashboard.bat` (or run `.\run_dashboard.bat` in PowerShell).  
Then open `http://localhost:8501` in your browser.

### 4. Power BI Desktop Setup
1. Open `Dashboard/AirQuality_DataSource.pbids` in Power BI Desktop and point to `Cleaned_Data/cleaned_air_quality.csv`.
2. Import `Dashboard/AQI_Theme.json` via **View → Themes → Browse for themes**.
3. Copy measures from `Dashboard/DAX_Measures.dax` following `Dashboard/PowerBI_Step_By_Step_Guide.md`.

---

## CPCB National AQI Reference Scale

| AQI Band | Category | Color | Hex Code | Health Impact Summary |
| :---: | :--- | :--- | :---: | :--- |
| `0 – 50` | **Good** | Green | `#00B050` | Minimal impact |
| `51 – 100` | **Satisfactory** | Light Green | `#92D050` | Minor breathing discomfort to sensitive people |
| `101 – 200` | **Moderate** | Yellow | `#FFFF00` | Breathing discomfort to people with lung/heart disease |
| `201 – 300` | **Poor** | Orange | `#FFC000` | Breathing discomfort to most people on prolonged exposure |
| `301 – 400` | **Very Poor** | Red | `#FF0000` | Respiratory illness on prolonged exposure |
| `401 – 500+` | **Severe** | Maroon | `#7E0023` | Affects healthy people and seriously impacts existing patients |

---

## Key References (Post-2023 Literature)

1. Y. Xie, M. Zhou, K. M. R. Hunt, and D. L. Mauzerall, "Recent PM2.5 air quality improvements in India benefited from meteorological variation," *Nature Sustainability*, vol. 7, pp. 642–651, 2024. DOI: `10.1038/s41893-024-01311-6`
2. S. Santra, "PM2.5 in India: spatiotemporal trends, source contributions, and health impacts," *Environmental Monitoring and Assessment*, vol. 197, no. 1, pp. 45–62, 2025. DOI: `10.1007/s10661-024-13421-2`
3. C. B. Pande et al., "Daily scale air quality index forecasting using bidirectional recurrent neural networks: Case study of Delhi, India," *Environmental Pollution*, vol. 353, art. 124040, 2024. DOI: `10.1016/j.envpol.2024.124040`
4. A. Kumar et al., "Prediction of Air Quality Index (AQI) using machine learning-based tree models—a case study of Gurugram City, India," *Theoretical and Applied Climatology*, vol. 156, pp. 1125–1142, 2025. DOI: `10.1007/s00704-025-05535-7`
5. V. Singh, R. Sharma, and A. Verma, "Data Imputation and Comparative Predictive Modeling for Urban AQI using CPCB CAAQMS Telemetry," *Journal of Scientific & Industrial Research*, vol. 83, pp. 312–325, 2024.
6. G. Sharma et al., "Comparative Analysis of Machine Learning Techniques in Air Quality Index (AQI) prediction in smart cities," *International Journal of System Assurance Engineering and Management*, vol. 15, pp. 3102–3118, 2024. DOI: `10.1007/s13198-024-02315-w`
