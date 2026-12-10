# Air Quality Intelligence - Viva & Faculty Presentation Deck

**Project Title:** Air Quality Intelligence: Interactive AQI Analysis and Pollution Visualization Across Indian Cities  
**Domain:** Environmental Data Analytics & Business Intelligence  
**Tech Stack:** Python (Pandas, NumPy, Matplotlib, Seaborn) | Power BI Desktop | Streamlit  

---

## Slide 1: Title & Executive Summary
- **Title**: Air Quality Intelligence
- **Subtitle**: Five-Year Multi-City Telemetry Analysis & Interactive Power BI Analytics
- **Key Message**: Moving beyond static pollution charts to deliver an intelligent, interactive environmental decision-support system analyzing 26 Indian cities.

---

## Slide 2: Problem Statement & Motivation
- **The Crisis**: Over 1.2 million premature deaths annually in India are attributed to ambient particulate exposure.
- **The Analytics Gap**:
  - Raw CPCB government bulletins are siloed and difficult for non-technical stakeholders to parse.
  - Sensor downtime creates irregular missing values that lead to erroneous zero-bias if improperly cleaned.
  - Absence of interactive visual tools connecting city geography, seasonal cycles, and clinical health alerts.

---

## Slide 3: Project Objectives & Scope
- **Scope**: 26 cities across 16 States/UTs over 5.5 years (2015–2020).
- **Core Goals**:
  1. Profile pollution levels across metropolitan hubs.
  2. Rank persistent pollution hotspots vs clean baselines.
  3. Characterize criteria pollutants ($PM_{2.5}, PM_{10}, NO_2, SO_2, CO, O_3$).
  4. Quantify seasonal variation (Winter vs Monsoon washout).
  5. Inter-pollutant Pearson correlation analysis.
  6. Deploy an interactive Power BI and Streamlit dashboard with CPCB-standard styling.

---

## Slide 4: End-to-End Implementation Architecture
```
[Raw CPCB city_day.csv (29,531 records)]
                  │
                  ▼
[Python Cleaning & Verification Pipeline]
  ├── Drop duplicates & parse standard dates
  ├── Handle 4,681 missing target AQI rows (15.85%)
  ├── STRICT NON-ZERO POLICY: Retain pollutant NaNs
  ├── Feature Engineering: Seasons, Year, Month, Day, DayOfWeek
  ├── Geospatial coordinates (Lat/Long) & Regional groupings
  └── CPCB AQI Categories, Severity Ranks & Health Advisories
                  │
                  ▼
[Cleaned Analytical Dataset (24,850 records, 33 attributes)]
                  │
        ┌─────────┴─────────┐
        ▼                   ▼
[Exploratory Data Analysis]  [Interactive Dashboards]
├── 10 High-Res Charts       ├── Power BI Desktop (.pbix, DAX, Theme)
└── Statistical Modeling     └── Streamlit Live Web App (app.py)
```

---

## Slide 5: Data Cleaning & Preprocessing Highlights
- **Total Initial Records**: 29,531 daily observations.
- **Records Retained**: 24,850 observations (100% valid AQI readings).
- **Critical Methodological Rule**: Missing pollutant measurements were **NOT replaced with zero**. Zero indicates completely unpolluted air; missing values represent sensor offline periods.
- **Geographic Enrichment**: Every record was mapped with accurate Latitude and Longitude to enable Power BI map rendering.

---

## Slide 6: National Pollution Hotspots vs Clean Baselines
- **Top 5 Pollution Hotspots (Mean AQI)**:
  1. **Ahmedabad**: 452.1 (Severe)
  2. **Delhi**: 259.5 (Poor)
  3. **Patna**: 240.8 (Poor)
  4. **Gurugram**: 225.1 (Poor)
  5. **Lucknow**: 218.0 (Poor)
- **Top 5 Cleanest Cities (Mean AQI)**:
  1. **Aizawl**: 34.8 (Good)
  2. **Shillong**: 53.8 (Satisfactory)
  3. **Coimbatore**: 73.0 (Satisfactory)
  4. **Thiruvananthapuram**: 75.9 (Satisfactory)
  5. **Ernakulam**: 92.4 (Satisfactory)
- **Key Insight**: Continental/Indo-Gangetic cities exhibit 5x to 12x higher pollution than coastal and northeastern hill regions.

---

## Slide 7: Seasonal Cyclicity & The Monsoon Washout
- **Winter (Dec–Feb)**: Mean AQI = **220.6**
  - Atmospheric boundary layer compression ($<200m$) and temperature inversions trap surface emissions.
- **Post-Monsoon (Oct–Nov)**: Mean AQI = **215.5**
  - Stubble burning, calm winds, and Diwali festivities trigger regional smog.
- **Summer (Mar–May)**: Mean AQI = **147.7**
  - High solar convection disperses particulate matter vertically.
- **Monsoon (Jun–Sep)**: Mean AQI = **115.6**
  - **47.6% drop in AQI** relative to winter due to precipitation scavenging (wet deposition).

---

## Slide 8: Multi-Pollutant Dynamics & Correlation Analysis
- **Correlation with National AQI**:
  - $PM_{10}$: $r = 0.803$ (Strongest linear driver)
  - $CO$: $r = 0.683$ (Combustion byproduct)
  - $PM_{2.5}$: $r = 0.659$ (Fine aerosol driver)
  - $NO_2$: $r = 0.537$ (Vehicular/thermal power marker)
  - $SO_2$: $r = 0.491$ (Industrial emissions)
  - $O_3$: $r = 0.199$ (Complex photochemical formation)
- **$PM_{2.5}$ Linear Fit**: $\text{AQI} = 1.25 \times PM_{2.5} + 71.9$ ($R^2 = 0.43$).

---

## Slide 9: Power BI Dashboard Architecture
- **Theme JSON**: Configured with official CPCB hex codes (`#00B050`, `#92D050`, `#FFFF00`, `#FFC000`, `#FF0000`, `#7E0023`).
- **DAX Measures**:
  - `Average AQI`, `Maximum AQI`, `Total Cities`, `Poor AQI Days`, `Poor AQI %`.
  - Dynamic `AQI Health Advisory` string measure updating on user selection.
- **Canvas Layout**:
  - **Top**: 4 KPI Summary Cards
  - **Left**: City & Date Slicers
  - **Center**: Geospatial Map of India
  - **Right**: AQI Category Donut Chart
  - **Bottom**: City-wise Ranking Bar, Monthly Trend Line, and Pollutant Breakdown Stacked Column.

---

## Slide 10: Academic Limitations & Regulatory Disclaimers
1. **Sub-Index Formula Causality**:
   - $\text{AQI} = \max(\text{Sub-Index}_i)$.
   - Because $PM_{2.5}$ and $PM_{10}$ frequently generate the highest sub-indices, their strong correlation with AQI is partly mathematical by design, rather than sole toxicological proof of causation.
2. **Missing Station Microclimates**:
   - City-level aggregation averages out curbside vs green park micro-variations.
3. **Data Gaps in VOCs**:
   - Hydrocarbons ($Benzene, Toluene, Xylene$) were monitored at only a subset of continuous ambient stations.

---

## Slide 11: Viva / Faculty Defense Cheat Sheet (Top Q&A)

**Q1: Why did you not impute missing pollutant values with zero or mean?**  
*Answer:* Filling missing pollutants with zero corrupts environmental baselines because 0.0 implies pristine air with zero pollutant particles. Imputing with mean introduces artificial variance reduction across seasonal shifts. Keeping them as NaN preserves statistical integrity.

**Q2: What is the significance of the $PM_{2.5}$ to $PM_{10}$ ratio?**  
*Answer:* A ratio $>0.6$ indicates combustion-dominated emissions (automobiles, biomass burning, diesel generators), whereas a ratio $<0.4$ indicates mechanical/crustal dust dominance (construction, road dust, arid winds).

**Q3: How does your Power BI dashboard update dynamically?**  
*Answer:* All visual components are connected to the central semantic model. When a user selects a city in the slicer, Power BI filters the underlying data table and recalculates all DAX measures (`Average AQI`, `Poor AQI %`, `AQI Health Advisory`) on the fly.

