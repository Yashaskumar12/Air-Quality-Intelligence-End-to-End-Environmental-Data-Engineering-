# Air Quality Intelligence: Interactive AQI Analysis and Pollution Visualization Across Indian Cities

**Academic Project Report**  
**Course / Domain:** Data Analytics & Environmental Visualization  
**Tools & Technologies:** Python (Pandas, NumPy, Matplotlib, Seaborn), Power BI Desktop, Streamlit  
**Dataset:** CPCB India Ambient Air Quality Telemetry (2015–2020)  

---

## Table of Contents
1. [Introduction](#1-introduction)
2. [Problem Statement](#2-problem-statement)
3. [Project Objectives](#3-project-objectives)
4. [Literature Review & Regulatory Standards](#4-literature-review--regulatory-standards)
5. [Dataset Description and Source](#5-dataset-description-and-source)
6. [Methodology & Architecture](#6-methodology--architecture)
7. [Python Data Cleaning & Feature Engineering](#7-python-data-cleaning--feature-engineering)
8. [Data Visualization Techniques & Rationale](#8-data-visualization-techniques--rationale)
9. [Power BI Dashboard Development & DAX Formulation](#9-power-bi-dashboard-development--dax-formulation)
10. [Results & Analytical Discussion](#10-results--analytical-discussion)
11. [Academic Limitations & Causality Considerations](#11-academic-limitations--causality-considerations)
12. [Conclusion & Future Scope](#12-conclusion--future-scope)
13. [References & Citations](#13-references--citations)

---

## 1. Introduction

Ambient air pollution in India has escalated into one of the most pressing public health and environmental crises of the 21st century. The rapid expansion of vehicular fleets, rapid industrialization, fossil-fuel power generation, brick kilns, construction dust, and bi-annual agricultural stubble burning have generated severe atmospheric degradation across diverse geographic landscapes.

However, air quality dynamics in India are not monolithic. Marked geographical, topographical, and meteorological disparities dictate that while Northern Indo-Gangetic Plains (IGP) experience catastrophic winter smog episodes with Air Quality Index (AQI) values frequently exceeding 400 ("Severe"), peninsular coastal hubs and North-Eastern regions often maintain moderate to satisfactory ambient baselines. 

This project, **"Air Quality Intelligence"**, bridges statistical computation and interactive business intelligence. By leveraging **Python** for automated data ingestion, rigor-checked cleaning, and exploratory data analysis (EDA), combined with **Power BI** for multidimensional interactive dashboarding, this project delivers a comprehensive intelligence platform to monitor, contrast, and interpret air pollution trends across 26 major Indian cities over a five-year longitudinal horizon (2015–2020).

---

## 2. Problem Statement

Air quality monitoring networks generate vast streams of high-frequency environmental telemetry. However, raw environmental records suffer from significant hurdles:
1. **Sensor Downtime & Missing Values**: Monitoring stations frequently experience maintenance downtime, calibration lapses, and power fluctuations, resulting in unevenly distributed missing values.
2. **Dimensional Complexity**: Ambient toxicity is dictated by multiple criteria pollutants ($PM_{2.5}, PM_{10}, NO_2, SO_2, CO, O_3, NH_3$), each measured in differing units ($\mu g/m^3$ vs $mg/m^3$) and possessing unique atmospheric residence lifetimes.
3. **Information Silos**: Raw government tabular reports lack intuitive, consumer-accessible, and decision-maker-friendly interactive visual representations. Stakeholders lack unified interfaces that link geographic location, seasonal cycles, pollutant concentrations, and health hazard alerts simultaneously.

The objective of this project is to eliminate these barriers by engineering an automated cleaning pipeline, deriving rigorous statistical insights, and deploying an interactive dashboard equipped with dynamic filtering, geospatial mapping, and clinical health advisories.

---

## 3. Project Objectives

The project accomplishes seven core technical and analytical milestones:
1. **Multi-City Environmental Profiling**: Ingest and audit 29,531 daily records across 26 Indian metropolitan and regional monitoring stations.
2. **Identification of Extremes**: Determine persistent national pollution hotspots (e.g., Ahmedabad, Delhi, Patna) versus low-pollution baselines (e.g., Aizawl, Shillong, Coimbatore).
3. **Pollutant Characterization**: Profile concentrations and mutual ratios among critical criteria pollutants ($PM_{2.5}, PM_{10}, NO_2, SO_2, CO, O_3$).
4. **Seasonal & Temporal Cyclicity**: Quantify variations across the four meteorological seasons (Winter, Summer, Monsoon, Post-Monsoon) and evaluate the annual monsoon precipitation cleansing effect.
5. **Collinearity & Correlation Analysis**: Quantify bivariate Pearson correlations across all monitored atmospheric contaminants.
6. **Particulate-to-AQI Dynamics**: Mathematically model the linear regression relationship between fine particulate matter ($PM_{2.5}$) and the resulting National AQI.
7. **Interactive Power BI Dashboard Engineering**: Build an interactive analytical dashboard featuring KPI cards, dynamic slicers, geospatial bubble maps, donut distributions, and health advisories aligned with Central Pollution Control Board (CPCB) standards.

---

## 4. Literature Review & Regulatory Standards

### 4.1 The Indian National Air Quality Index (NAQI) Framework
In October 2014, the Ministry of Environment, Forest and Climate Change (MoEFCC), along with the Central Pollution Control Board (CPCB) and IIT Kanpur, launched the National Air Quality Index (NAQI). NAQI translates complex atmospheric pollutant concentrations into a single numerical index ranging from 0 to 500+, segmented into six color-coded severity tiers:

$$\text{Sub-Index } I_p = \frac{I_{HI} - I_{LO}}{B_{HI} - B_{LO}} \cdot (C_p - B_{LO}) + I_{LO}$$

$$\text{Overall AQI} = \max(I_1, I_2, I_3, \dots, I_n)$$

*Subject to the CPCB rule that an overall AQI can only be calculated if at least three pollutants are monitored, one of which must be either $PM_{2.5}$ or $PM_{10}$.*

| AQI Band | Category | Color Code | Hex Code | Associated Clinical Health Advisory |
| :--- | :--- | :--- | :--- | :--- |
| **0 – 50** | **Good** | Green | `#00B050` | Minimal impact. Safe for all outdoor activities. |
| **51 – 100** | **Satisfactory** | Light Green | `#92D050` | Minor breathing discomfort to sensitive individuals. |
| **101 – 200** | **Moderate** | Yellow | `#FFFF00` | Breathing discomfort to people with lung/heart disease. |
| **201 – 300** | **Poor** | Orange | `#FFC000` | Breathing discomfort to most people on prolonged exposure. |
| **301 – 400** | **Very Poor** | Red | `#FF0000` | Respiratory illness on prolonged exposure. |
| **401 – 500+** | **Severe** | Maroon | `#7E0023` | Respiratory distress even among healthy individuals; serious crisis. |

---

## 5. Dataset Description and Source

The primary dataset employed in this project is the **India Air Quality Data (2015–2020)** published on Kaggle by Rohan Rao, compiled from official hourly and daily bulletins released by the **Central Pollution Control Board (CPCB)**, New Delhi.

### 5.1 Dataset Specifications:
- **File Name**: `city_day.csv`
- **Total Initial Records**: 29,531 daily observations
- **Temporal Horizon**: January 1, 2015 – July 1, 2020 (5.5 years)
- **Geographical Scope**: 26 cities across 16 States/UTs

### 5.2 Attribute Dictionary & Initial Audit:

| Column | Data Type | Physical Meaning | Missing Count | Missing % |
| :--- | :--- | :--- | :--- | :--- |
| `City` | String | Name of the monitored city | 0 | 0.00% |
| `Date` | String | Measurement date (`YYYY-MM-DD`) | 0 | 0.00% |
| `PM2.5` | Float | Particulate Matter $< 2.5\,\mu m$ ($\mu g/m^3$) | 4,598 | 15.57% |
| `PM10` | Float | Particulate Matter $< 10\,\mu m$ ($\mu g/m^3$) | 11,140 | 37.72% |
| `NO` | Float | Nitric Oxide ($\mu g/m^3$) | 3,582 | 12.13% |
| `NO2` | Float | Nitrogen Dioxide ($\mu g/m^3$) | 3,585 | 12.14% |
| `NOx` | Float | Total Oxides of Nitrogen ($\mu g/m^3$) | 4,185 | 14.17% |
| `NH3` | Float | Ammonia ($\mu g/m^3$) | 10,328 | 34.97% |
| `CO` | Float | Carbon Monoxide ($mg/m^3$) | 2,059 | 6.97% |
| `SO2` | Float | Sulphur Dioxide ($\mu g/m^3$) | 3,854 | 13.05% |
| `O3` | Float | Ground-level Ozone ($\mu g/m^3$) | 4,022 | 13.62% |
| `Benzene` | Float | Volatile Organic Compound ($\mu g/m^3$) | 5,623 | 19.04% |
| `Toluene` | Float | Volatile Organic Compound ($\mu g/m^3$) | 8,041 | 27.23% |
| `Xylene` | Float | Volatile Organic Compound ($\mu g/m^3$) | 18,109 | 61.32% |
| `AQI` | Float | Calculated Air Quality Index | 4,681 | 15.85% |
| `AQI_Bucket`| String | Category assigned by monitoring agency | 4,681 | 15.85% |

---

## 6. Methodology & Architecture

The project execution follows an end-to-end data analytics workflow:

```
[Raw CPCB Dataset: city_day.csv]
              │
              ▼
[Python Cleaning & Verification Pipeline]
  ├── Date formatting & duplicate removal
  ├── Handling missing AQI (4,681 rows dropped)
  ├── Strict NaN preservation for missing pollutants (Zero-imputation avoided)
  ├── Feature Engineering: Year, Month, Day, DayOfWeek
  ├── Meteorological Seasons: Winter, Summer, Monsoon, Post-Monsoon
  ├── Geospatial Coordinates & Regional Categorization
  └── CPCB AQI Categories, Rank & Health Advisories
              │
              ▼
[Cleaned Dataset: cleaned_air_quality.csv (24,850 rows, 33 columns)]
              │
      ┌───────┴────────────────────────┐
      ▼                                ▼
[Python Statistical & EDA Module]   [Power BI & Streamlit Dashboards]
  ├── Correlation Heatmaps            ├── Interactive KPI Cards
  ├── OLS Linear Regression           ├── City Slicers & Date Range
  ├── Seasonal Boxplots               ├── Geospatial Bubble Map
  └── Hotspot Rankings                ├── AQI Category Donut
                                      └── Pollutant Stacked Columns
```

---

## 7. Python Data Cleaning & Feature Engineering

### 7.1 Data Cleaning Decisions & Rules
1. **Deduplication**: Audited with `df.duplicated().sum()`. Zero exact duplicate rows existed.
2. **Exclusion of Records Lacking AQI**: AQI is the core target metric. The 4,681 records missing AQI (15.85%) were excluded, retaining **24,850 validated daily records**.
3. **Non-Zero Imputation Rule for Pollutants**: A critical principle of environmental data science is that **missing pollutant values must NEVER be filled with zero**. A reading of 0.0 represents pristine air completely devoid of pollutant molecules, which distorts statistical averages downward. Missing readings reflect sensor downtime, power outages, or absence of specific analyzers at a station. Hence, missing values were strictly preserved as `NaN`.

### 7.2 Feature Engineering
- **Temporal Decomposition**: Extracted `Year` (2015–2020), `Month` (1–12), `Month_Name` (Jan–Dec), `Day`, and `Day_of_Week`.
- **Meteorological Seasons**:
  - **Winter**: December, January, February
  - **Summer (Pre-Monsoon)**: March, April, May
  - **Monsoon**: June, July, August, September
  - **Post-Monsoon (Autumn)**: October, November
- **Geographic Enrichment**: Mapped every city to its official `State`, `Region` (North, South, East, West, Central, North East), `Latitude`, and `Longitude`.
- **Particulate Ratio ($PM_{2.5}/PM_{10}$)**: Computed to assess whether ambient air is dominated by fine combustion aerosols ($> 0.6$) or coarse mechanical/crustal dust ($< 0.4$).

---

## 8. Data Visualization Techniques & Rationale

Ten dedicated visualizations were engineered to answer specific environmental and analytical questions:

| Visual # | Artifact File | Chart Type | Analytical Purpose & Justification |
| :--- | :--- | :--- | :--- |
| **01** | `01_aqi_kpi_summary.png` | Multi-Metric KPI Cards | Summarizes high-level national metrics (National Mean AQI = 166.5, Peak AQI = 2049, Hotspot = Ahmedabad, Poor+ Days = 26.0%). |
| **02** | `02_city_aqi_ranking.png` | Horizontal Bar Chart | Ranks all 26 cities from cleanest to most polluted, with CPCB color thresholds for intuitive benchmark comparison. |
| **03** | `03_monthly_aqi_trend.png` | Multi-Line Time Series | Highlights the annual seasonal curve with winter/post-monsoon peaks and summer/monsoon troughs. |
| **04** | `04_pollutant_concentrations.png` | Stacked Column Chart | Compares criteria pollutant concentrations across major urban centers. |
| **05** | `05_aqi_category_distribution.png` | Donut Chart | Shows national proportions: Moderate (35.5%), Satisfactory (33.1%), Poor (11.2%), Very Poor (9.4%), Good (5.4%), Severe (5.4%). |
| **06** | `06_pollutant_correlation_heatmap.png` | Correlation Heatmap | Quantifies collinearity among pollutants and AQI via Pearson correlation coefficients. |
| **07** | `07_aqi_vs_pm25_scatter.png` | Scatter Plot + OLS Fit | Illustrates the strong linear dependency of AQI on $PM_{2.5}$ ($r = 0.66, y = 1.25x + 71.9$). |
| **08** | `08_seasonal_pollution_comparison.png` | Comparative Boxplot | Contrasts AQI distributions across Winter (Mean 220.6), Post-Monsoon (215.5), Summer (147.7), and Monsoon (115.6). |
| **09** | `09_pollution_hotspots_top5.png` | Diverging Bar Chart | Contrasts the 5 worst hotspots (Ahmedabad, Delhi, Patna, Gurugram, Lucknow) against the 5 cleanest cities (Aizawl, Shillong, Coimbatore, Thiruvananthapuram, Ernakulam). |
| **10** | `10_india_aqi_geo_map.png` | Geospatial Bubble Map | Positions cities by exact latitude/longitude coordinates, encoding average AQI through bubble size and color gradient. |

---

## 9. Power BI Dashboard Development & DAX Formulation

The cleaned dataset `cleaned_air_quality.csv` is deployed to Power BI Desktop through a structured data model and custom DAX measures.

### 9.1 Core DAX Measures

```dax
// 1. Average AQI across active filters
Average AQI = AVERAGE(cleaned_air_quality[AQI])

// 2. Maximum AQI observed
Maximum AQI = MAX(cleaned_air_quality[AQI])

// 3. Count of Distinct Monitored Cities
Total Cities = DISTINCTCOUNT(cleaned_air_quality[City])

// 4. Days Exceeding Poor Threshold (> 200)
Poor AQI Days = 
CALCULATE(
    COUNTROWS(cleaned_air_quality),
    cleaned_air_quality[AQI] > 200
)

// 5. Proportion of Hazardous Days
Poor AQI Percentage = 
DIVIDE([Poor AQI Days], COUNTROWS(cleaned_air_quality), 0)

// 6. Dynamic Clinical Advisory
AQI Health Advisory = 
SWITCH(
    TRUE(),
    [Average AQI] <= 50, "🟢 GOOD: Minimal health impact. Air quality is safe.",
    [Average AQI] <= 100, "🟢 SATISFACTORY: Minor breathing discomfort to sensitive individuals.",
    [Average AQI] <= 200, "🟡 MODERATE: Breathing discomfort to people with lung/heart disease.",
    [Average AQI] <= 300, "🟠 POOR: Breathing discomfort to most people on prolonged exposure.",
    [Average AQI] <= 400, "🔴 VERY POOR: Respiratory illness on prolonged exposure.",
    "🟣 SEVERE: Emergency! Severe respiratory impact across healthy population."
)
```

### 9.2 Custom CPCB Theme JSON Integration
A dedicated Power BI theme file `Dashboard/AQI_Theme.json` sets the exact hex codes defined by CPCB, guaranteeing consistency across all visual elements.

---

## 10. Results & Analytical Discussion

### 10.1 National Pollution Hotspots vs Clean Baselines
The statistical ranking reveals a profound North-South and Continental-Coastal disparity:

| Rank | Top 5 Pollution Hotspots | Mean AQI | Region | Rank | Top 5 Cleanest Cities | Mean AQI | Region |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: | :--- |
| **1** | **Ahmedabad** | **452.1** | West | **1** | **Aizawl** | **34.8** | North East |
| **2** | **Delhi** | **259.5** | North | **2** | **Shillong** | **53.8** | North East |
| **3** | **Patna** | **240.8** | East | **3** | **Coimbatore** | **73.0** | South |
| **4** | **Gurugram** | **225.1** | North | **4** | **Thiruvananthapuram** | **75.9** | South |
| **5** | **Lucknow** | **218.0** | North | **5** | **Ernakulam** | **92.4** | South |

- **Hotspot Dynamics**: Northern and Gangetic cities suffer from geographic landlocking, high vehicular densities, intensive winter biomass combustion, and local thermal inversions that trap particulate matter near the surface.
- **Clean Basin Dynamics**: North-Eastern mountain cities (Aizawl, Shillong) benefit from high forest cover and minimal heavy industry, while coastal Southern cities benefit from marine boundary layer circulation and sea breezes that disperse pollutants.

### 10.2 Pronounced Seasonal Disparities
Aggregating the 24,850 observations by meteorological season demonstrates severe cyclicity:
- **Winter (Dec–Feb)**: Mean AQI = **220.6** (Poor category). Low ambient temperatures and nocturnal radiation inversions compress the atmospheric mixing height to under 200 meters.
- **Post-Monsoon (Oct–Nov)**: Mean AQI = **215.5**. Driven by regional paddy residue (parali) burning in Northwestern states, coinciding with festive firecracker emissions and dropping wind speeds.
- **Summer (Mar–May)**: Mean AQI = **147.7**. Strong solar insolation expands mixing heights to $>1,500$ meters, dispersing emissions despite regional dust storms.
- **Monsoon (Jun–Sep)**: Mean AQI = **115.6**. Represents a **47.6% reduction in AQI** relative to winter, resulting from precipitation scavenging (wet deposition) washing particulate matter out of the troposphere.

### 10.3 Pollutant Association with AQI
Pearson correlation analysis across 10 atmospheric parameters confirms:
1. **$PM_{10}$** ($r = 0.803$): Strongest single correlation with overall AQI.
2. **$CO$** ($r = 0.683$): Second highest correlation, reflecting incomplete combustion from transport and biomass.
3. **$PM_{2.5}$** ($r = 0.659$): Highly correlated fine aerosol driver.
4. **$NO_2$** ($r = 0.537$) & **$SO_2$** ($r = 0.491$): Moderately correlated industrial/transport markers.
5. **$O_3$** ($r = 0.199$): Weak correlation, reflecting secondary photochemical formation dynamics.

---

## 11. Academic Limitations & Causality Considerations

1. **Sub-Index Mathematical Causality Caveat**:  
   Under the CPCB NAQI formula, the overall AQI is defined as $\max(I_{PM2.5}, I_{PM10}, \dots)$. Because $PM_{2.5}$ and $PM_{10}$ frequently generate the highest sub-indices in Indian urban airsheds, the high mathematical correlation ($r = 0.66$ and $r = 0.80$) reflects index design mechanics and does not independently prove that $PM_{2.5}$ was the sole toxicological cause of air quality degradation.
2. **Missing Volatile Organic Compound Telemetry**:  
   Gaseous hydrocarbon measurements (e.g., Xylene: 61.3% missing, Toluene: 27.2% missing) were monitored at only a subset of stations during 2015–2020.
3. **Station-Level Aggregation to City Scale**:  
   The dataset averages multiple monitoring stations within each city into daily city-level metrics, smoothing out localized roadside vs residential hotspot variations.

---

## 12. Conclusion & Future Scope

### 12.1 Conclusion
The **Air Quality Intelligence** project successfully demonstrates how modern data analytics and business intelligence can transform raw, fragmented environmental data into actionable insights:
- Standardized and enriched 24,850 multi-year records across 26 Indian cities.
- Quantified regional and seasonal dynamics, identifying a 47.6% seasonal drop in pollution from winter to monsoon.
- Deployed interactive dashboards in both Power BI and Streamlit with CPCB-standard visualizations, dynamic slicers, and clinical health advisories.

### 12.2 Future Scope
1. **Machine Learning Predictive Forecasting**: Incorporating LSTM (Long Short-Term Memory) or XGBoost models to forecast 24- to 72-hour AQI based on meteorological parameters (wind speed, relative humidity, boundary layer height).
2. **Live CPCB API Integration**: Connecting Power BI directly to the Central Pollution Control Board / Open Government Data (data.gov.in) real-time APIs for automated daily refreshes.
3. **Hyperlocal Sensor Networks**: Integrating low-cost IoT sensor data to drill down from city-wide aggregates to ward- and neighborhood-level pollution maps.

---

## 13. References & Citations

1. Central Pollution Control Board (CPCB), Ministry of Environment, Forest and Climate Change, Govt. of India. *National Air Quality Index (NAQI) Final Report*, 2014–2015.
2. Rao, Rohan. *Air Quality Data in India (2015–2020)*. Kaggle Open Datasets Repository. Available at: `https://www.kaggle.com/datasets/rohanrao/air-quality-data-in-india`.
3. Open Government Data (OGD) Platform India. *Real-time National Air Quality Index*. Available at: `https://data.gov.in`.
4. OpenAQ Community. *Global Open Air Quality Data Platform*. Available at: `https://openaq.org`.
5. World Health Organization (WHO). *WHO Global Air Quality Guidelines: Particulate matter (PM2.5 and PM10), ozone, nitrogen dioxide, sulfur dioxide and carbon monoxide*, 2021.

