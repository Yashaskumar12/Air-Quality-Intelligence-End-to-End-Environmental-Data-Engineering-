# Power BI Implementation Guide: Air Quality Intelligence Dashboard

This step-by-step operational guide instructs how to build and configure the **Air Quality Intelligence Dashboard** in **Microsoft Power BI Desktop**, matching the architecture and visual wireframe required for academic and professional review.

---

## Step 1: Loading Dataset into Power BI Desktop

1. Open **Power BI Desktop**.
2. Click **Get Data** > **Text/CSV**.
3. Navigate to and select:
   `c:\Users\gg874\Data Vizuvalization\Cleaned_Data\cleaned_air_quality.csv`  
   *(Alternative: Simply double-click the included `Dashboard/AirQuality_DataSource.pbids` file).*
4. In the preview window, click **Transform Data** to open the **Power Query Editor**.

---

## Step 2: Data Types & Geospatial Categorization (Power Query)

Verify and set the following data types in the Power Query formula bar or column headers:

| Column Name | Data Type | Notes / Modeling Category |
| :--- | :--- | :--- |
| `Date` | Date | Standard ISO Date (`YYYY-MM-DD`) |
| `City` | Text | Data Category: **City** |
| `State` | Text | Data Category: **State or Province** |
| `Region` | Text | Categorical (North, South, East, West, Central, North East) |
| `Latitude` | Decimal Number | Data Category: **Latitude** (Required for map pinpointing) |
| `Longitude` | Decimal Number | Data Category: **Longitude** (Required for map pinpointing) |
| `AQI` | Whole Number / Decimal | Target measure |
| `AQI_Category` | Text | CPCB classification |
| `AQI_Severity_Rank` | Whole Number | Sort `AQI_Category` by this column |
| `Season` | Text | Winter, Summer, Monsoon, Post-Monsoon |
| `PM2.5`, `PM10`, `NO2`, etc. | Decimal Number | Criteria pollutant concentrations |

### Important Sort Column Setting:
- In Data View, select `AQI_Category`.
- In the top ribbon, click **Column Tools** > **Sort by Column** > select **`AQI_Severity_Rank`**. This ensures donut charts and legends sort logically (`Good` → `Satisfactory` → `Moderate` → `Poor` → `Very Poor` → `Severe`) rather than alphabetically.

Click **Close & Apply**.

---

## Step 3: Apply the CPCB Color Theme

1. In Power BI Desktop, click the **View** tab on the top ribbon.
2. In the **Themes** dropdown, click **Browse for themes...**.
3. Select `c:\Users\gg874\Data Vizuvalization\Dashboard\AQI_Theme.json`.
4. Power BI will instantly configure the palette to adhere to India National AQI standards:
   - **Good (0–50)**: Green (`#00B050`)
   - **Satisfactory (51–100)**: Light Green (`#92D050`)
   - **Moderate (101–200)**: Yellow (`#FFD700`)
   - **Poor (201–300)**: Orange (`#FF9933`)
   - **Very Poor (301–400)**: Red (`#FF3333`)
   - **Severe (401–500+)**: Maroon (`#7E0023`)

---

## Step 4: Add DAX Measures

In the **Modeling** tab, click **New Measure** and add the DAX measures from `Dashboard/DAX_Measures.dax`.

### Core DAX Formulas:

```dax
// Average AQI
Average AQI = AVERAGE(cleaned_air_quality[AQI])

// Maximum AQI
Maximum AQI = MAX(cleaned_air_quality[AQI])

// Total Monitored Cities
Total Cities = DISTINCTCOUNT(cleaned_air_quality[City])

// Poor & Severe Days
Poor AQI Days = 
CALCULATE(
    COUNTROWS(cleaned_air_quality),
    cleaned_air_quality[AQI] > 200
)

// Poor AQI Percentage
Poor AQI Percentage = 
DIVIDE(
    [Poor AQI Days],
    COUNTROWS(cleaned_air_quality),
    0
)

// Dynamic Health Advisory Banner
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

---

## Step 5: Dashboard Visual Layout & Grid Arrangement

Arrange the canvas following the layout recommended in Section 7 of the project specification:

```
+---------------------------------------------------------------------------------------------------+
|  [Logo & Title: Air Quality Intelligence]               [Dynamic Health Advisory Banner]          |
+---------------------------------------------------------------------------------------------------+
|  [KPI 1: Avg AQI]     |  [KPI 2: Max AQI]     |  [KPI 3: Hotspot City] |  [KPI 4: Poor Days %]    |
+-----------------------+-----------------------+------------------------+--------------------------+
| LEFT SLICERS          | CENTER MAP VISUAL                              | RIGHT DONUT CHART        |
| - City Slicer (List)  | - India Map                                    | - AQI Category           |
| - Date Range Slider   |   * Latitude -> Latitude                       |   Distribution           |
| - Season Slicer       |   * Longitude -> Longitude                     |   * Legend: AQI_Category |
| - Focus City (Yes/No) |   * Bubble Size -> Average AQI                 |   * Values: Count Days   |
+-----------------------+------------------------------------------------+--------------------------+
| BOTTOM LEFT           | BOTTOM CENTER                                  | BOTTOM RIGHT             |
| City-Wise AQI Ranking | Monthly AQI Trend                              | Pollutant Breakdown      |
| - Clustered Bar Chart | - Line Chart                                   | - Stacked Column Chart   |
|   * Y-axis: City      |   * X-axis: Month_Name                         |   * X-axis: City         |
|   * X-axis: Avg AQI   |   * Y-axis: Average AQI                        |   * Y-axis: PM2.5, PM10, |
|                       |   * Legend: Year                               |             NO2, SO2, CO |
+---------------------------------------------------------------------------------------------------+
```

---

## Step 6: Step-by-Step Configuration of Each Visual

### 1. KPI Cards (Top Row)
- Add 4 **Card** visuals across the top canvas.
- **Card 1**: Fields -> `Average AQI` (Display format: `0.0`). Title: "Average AQI".
- **Card 2**: Fields -> `Maximum AQI`. Title: "Peak AQI Recorded".
- **Card 3**: Fields -> `Most Polluted City Name`. Title: "Pollution Hotspot".
- **Card 4**: Fields -> `Poor AQI Percentage` (Display format: `0.0%`). Title: "Poor/Severe Days".

### 2. Slicers (Left Column)
- **Slicer 1 (City)**: Field -> `cleaned_air_quality[City]`. Format: Dropdown or search checklist.
- **Slicer 2 (Date Range)**: Field -> `cleaned_air_quality[Date]`. Format: Between slider.
- **Slicer 3 (Season)**: Field -> `cleaned_air_quality[Season]`. Format: Tile or Vertical List.

### 3. India Air Quality Map (Center)
- Select the **Map** visual (or **Azure Map**).
- **Latitude**: `cleaned_air_quality[Latitude]`
- **Longitude**: `cleaned_air_quality[Longitude]`
- **Location**: `cleaned_air_quality[City]`
- **Bubble Size**: `[Average AQI]`
- **Tooltips**: `City`, `State`, `[Average AQI]`, `[Average PM2.5]`, `[AQI Category]`

### 4. AQI Category Donut Chart (Right)
- Select **Donut Chart**.
- **Legend**: `cleaned_air_quality[AQI_Category]`
- **Values**: Count of `Date` (or `[Total Records Analyzed]`)
- Data colors will automatically correspond to the CPCB theme.

### 5. City-Wise AQI Comparison (Bottom Left)
- Select **Clustered Bar Chart**.
- **Y-axis**: `cleaned_air_quality[City]`
- **X-axis**: `[Average AQI]`
- Sort axis: `[Average AQI]` descending.

### 6. Monthly Trend Line Chart (Bottom Center)
- Select **Line Chart**.
- **X-axis**: `cleaned_air_quality[Month_Name]` (Sorted by `Month`)
- **Y-axis**: `[Average AQI]`
- **Legend / Secondary**: `cleaned_air_quality[Year]`

### 7. Pollutant Contribution Stacked Column Chart (Bottom Right)
- Select **Stacked Column Chart**.
- **X-axis**: `cleaned_air_quality[City]`
- **Y-axis**: `[Average PM2.5]`, `[Average PM10]`, `[Average NO2]`, `[Average SO2]`, `[Average CO]`, `[Average O3]`

---

## Step 7: Saving the Project

1. Click **File** > **Save As**.
2. Save the workbook as:
   `c:\Users\gg874\Data Vizuvalization\Dashboard\AQI_Dashboard.pbix`

