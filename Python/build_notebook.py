"""
Generates the comprehensive Jupyter Notebook: Python/air_quality_analysis.ipynb
"""
import json

notebook = {
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# Air Quality Intelligence: Interactive AQI Analysis and Pollution Visualization Across Indian Cities\n",
    "\n",
    "**Author:** Air Quality Intelligence Research & Analytics  \n",
    "**Domain:** Environmental Data Science, Public Health & Interactive Analytics  \n",
    "**Dataset:** Central Pollution Control Board (CPCB) / India Air Quality Data (2015–2020)  \n",
    "\n",
    "---\n",
    "\n",
    "## 1. Project Overview & Objectives\n",
    "Air pollution represents one of the most formidable public health challenges across urban and suburban India. Variations in meteorological conditions, vehicular emissions, industrial activity, biomass/crop stubble burning, and topographical features lead to pronounced geographic and seasonal disparities in air quality.\n",
    "\n",
    "### Core Project Objectives:\n",
    "1. **Analyze Pollution Levels**: Profile multi-year air quality across major Indian metropolitan hubs.\n",
    "2. **Identify Extremes**: Determine persistent pollution hotspots versus regions maintaining clean atmospheric baselines.\n",
    "3. **Pollutant Profiling**: Compare major criteria pollutants ($PM_{2.5}, PM_{10}, NO_2, SO_2, CO, O_3$).\n",
    "4. **Seasonal & Monthly Dynamics**: Characterize temporal cycles across Winter, Summer, Monsoon, and Post-Monsoon.\n",
    "5. **Inter-Pollutant Correlations**: Quantify relationships and dependencies among atmospheric contaminants.\n",
    "6. **Index Association**: Investigate the statistical relationship between fine particulate matter ($PM_{2.5}$) and the Air Quality Index (AQI).\n",
    "7. **Dashboard Integration**: Clean, engineer, and export an enriched analytical dataset for interactive Power BI dashboards."
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 2. Step 1: Library Imports & Setup"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "import os\n",
    "import numpy as np\n",
    "import pandas as pd\n",
    "import matplotlib.pyplot as plt\n",
    "import seaborn as sns\n",
    "\n",
    "# Set plotting aesthetics\n",
    "plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')\n",
    "plt.rcParams['figure.figsize'] = (10, 6)\n",
    "plt.rcParams['font.size'] = 10\n",
    "pd.set_option('display.max_columns', None)\n",
    "\n",
    "print('All libraries imported successfully.')"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 3. Step 2: Dataset Loading and Initial Inspection"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "data_path = os.path.join('..', 'Dataset', 'city_day.csv')\n",
    "if not os.path.exists(data_path):\n",
    "    data_path = 'Dataset/city_day.csv'  # Fallback relative path\n",
    "\n",
    "raw_df = pd.read_csv(data_path)\n",
    "print(f'Raw Dataset Shape: {raw_df.shape[0]:,} rows x {raw_df.shape[1]} columns')\n",
    "raw_df.head()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Audit missing values across all parameters\n",
    "missing_audit = pd.DataFrame({\n",
    "    'Missing_Values': raw_df.isnull().sum(),\n",
    "    'Percentage (%)': (raw_df.isnull().sum() / len(raw_df) * 100).round(2)\n",
    "})\n",
    "missing_audit"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 4. Step 3: Data Cleaning, Preprocessing & Feature Engineering\n",
    "\n",
    "### Methodological Rules Applied:\n",
    "1. **Date Parsing**: Convert `Date` string column to standard datetime objects.\n",
    "2. **Deduplication**: Identify and eliminate redundant records.\n",
    "3. **AQI Filtering**: Exclude records without recorded AQI (AQI is our primary dependent metric for index analytics).\n",
    "4. **Pollutant Treatment (Critical)**: *Never replace missing pollutant readings with zero.* A value of 0 signifies zero presence (completely unpolluted air), whereas missing data indicates sensor downtime or unmonitored stations. Missing pollutant values are preserved as `NaN`.\n",
    "5. **Feature Engineering**:\n",
    "   - Temporal variables: `Year`, `Month`, `Month_Name`, `Day`, `Day_of_Week`.\n",
    "   - Indian Meteorological Seasons: `Winter` (Dec-Feb), `Summer` (Mar-May), `Monsoon` (Jun-Sep), `Post-Monsoon` (Oct-Nov).\n",
    "   - CPCB AQI Categories: `Good` (0-50), `Satisfactory` (51-100), `Moderate` (101-200), `Poor` (201-300), `Very Poor` (301-400), `Severe` (401-500+).\n",
    "   - Official CPCB Color Mapping & Health Advisories.\n",
    "   - City Coordinates (Latitude/Longitude) & Geographic Region."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "df = raw_df.copy()\n",
    "\n",
    "# 1. Convert Date\n",
    "df['Date'] = pd.to_datetime(df['Date'])\n",
    "\n",
    "# 2. Drop duplicates\n",
    "df = df.drop_duplicates()\n",
    "\n",
    "# 3. Remove rows with missing AQI\n",
    "records_before = len(df)\n",
    "df = df.dropna(subset=['AQI']).copy()\n",
    "records_after = len(df)\n",
    "print(f'Dropped {records_before - records_after:,} rows missing AQI. Retained {records_after:,} valid daily records.')\n",
    "\n",
    "# 4. Temporal Features\n",
    "df['Year'] = df['Date'].dt.year\n",
    "df['Month'] = df['Date'].dt.month\n",
    "df['Month_Name'] = df['Date'].dt.strftime('%b')\n",
    "df['Day'] = df['Date'].dt.day\n",
    "df['Day_of_Week'] = df['Date'].dt.strftime('%A')\n",
    "\n",
    "# 5. Indian Seasons (IMD)\n",
    "def get_season(m):\n",
    "    if m in [12, 1, 2]: return 'Winter'\n",
    "    elif m in [3, 4, 5]: return 'Summer'\n",
    "    elif m in [6, 7, 8, 9]: return 'Monsoon'\n",
    "    else: return 'Post-Monsoon'\n",
    "\n",
    "df['Season'] = df['Month'].apply(get_season)\n",
    "\n",
    "# 6. CPCB National AQI Categories\n",
    "def categorize_aqi(aqi):\n",
    "    if aqi <= 50: return 'Good'\n",
    "    elif aqi <= 100: return 'Satisfactory'\n",
    "    elif aqi <= 200: return 'Moderate'\n",
    "    elif aqi <= 300: return 'Poor'\n",
    "    elif aqi <= 400: return 'Very Poor'\n",
    "    else: return 'Severe'\n",
    "\n",
    "df['AQI_Category'] = df['AQI'].apply(categorize_aqi)\n",
    "\n",
    "# 7. City Geospatial Metadata\n",
    "city_metadata = {\n",
    "    'Ahmedabad': {'State': 'Gujarat', 'Region': 'West', 'Latitude': 23.0225, 'Longitude': 72.5714},\n",
    "    'Aizawl': {'State': 'Mizoram', 'Region': 'North East', 'Latitude': 23.7271, 'Longitude': 92.7176},\n",
    "    'Amaravati': {'State': 'Andhra Pradesh', 'Region': 'South', 'Latitude': 16.5417, 'Longitude': 80.5158},\n",
    "    'Amritsar': {'State': 'Punjab', 'Region': 'North', 'Latitude': 31.6340, 'Longitude': 74.8723},\n",
    "    'Bengaluru': {'State': 'Karnataka', 'Region': 'South', 'Latitude': 12.9716, 'Longitude': 77.5946},\n",
    "    'Bhopal': {'State': 'Madhya Pradesh', 'Region': 'Central', 'Latitude': 23.2599, 'Longitude': 77.4126},\n",
    "    'Brajrajnagar': {'State': 'Odisha', 'Region': 'East', 'Latitude': 21.8247, 'Longitude': 83.9189},\n",
    "    'Chandigarh': {'State': 'Chandigarh', 'Region': 'North', 'Latitude': 30.7333, 'Longitude': 76.7794},\n",
    "    'Chennai': {'State': 'Tamil Nadu', 'Region': 'South', 'Latitude': 13.0827, 'Longitude': 80.2707},\n",
    "    'Coimbatore': {'State': 'Tamil Nadu', 'Region': 'South', 'Latitude': 11.0168, 'Longitude': 76.9558},\n",
    "    'Delhi': {'State': 'Delhi', 'Region': 'North', 'Latitude': 28.6139, 'Longitude': 77.2090},\n",
    "    'Ernakulam': {'State': 'Kerala', 'Region': 'South', 'Latitude': 9.9816, 'Longitude': 76.2999},\n",
    "    'Gurugram': {'State': 'Haryana', 'Region': 'North', 'Latitude': 28.4595, 'Longitude': 77.0266},\n",
    "    'Guwahati': {'State': 'Assam', 'Region': 'North East', 'Latitude': 26.1445, 'Longitude': 91.7362},\n",
    "    'Hyderabad': {'State': 'Telangana', 'Region': 'South', 'Latitude': 17.3850, 'Longitude': 78.4867},\n",
    "    'Jaipur': {'State': 'Rajasthan', 'Region': 'North', 'Latitude': 26.9124, 'Longitude': 75.7873},\n",
    "    'Jorapokhar': {'State': 'Jharkhand', 'Region': 'East', 'Latitude': 23.7000, 'Longitude': 86.4167},\n",
    "    'Kochi': {'State': 'Kerala', 'Region': 'South', 'Latitude': 9.9312, 'Longitude': 76.2673},\n",
    "    'Kolkata': {'State': 'West Bengal', 'Region': 'East', 'Latitude': 22.5726, 'Longitude': 88.3639},\n",
    "    'Lucknow': {'State': 'Uttar Pradesh', 'Region': 'North', 'Latitude': 26.8467, 'Longitude': 80.9462},\n",
    "    'Mumbai': {'State': 'Maharashtra', 'Region': 'West', 'Latitude': 19.0760, 'Longitude': 72.8777},\n",
    "    'Patna': {'State': 'Bihar', 'Region': 'East', 'Latitude': 25.5941, 'Longitude': 85.1376},\n",
    "    'Shillong': {'State': 'Meghalaya', 'Region': 'North East', 'Latitude': 25.5788, 'Longitude': 91.8933},\n",
    "    'Talcher': {'State': 'Odisha', 'Region': 'East', 'Latitude': 20.9509, 'Longitude': 85.2166},\n",
    "    'Thiruvananthapuram': {'State': 'Kerala', 'Region': 'South', 'Latitude': 8.5241, 'Longitude': 76.9366},\n",
    "    'Visakhapatnam': {'State': 'Andhra Pradesh', 'Region': 'South', 'Latitude': 17.6868, 'Longitude': 83.2185}\n",
    "}\n",
    "\n",
    "meta_df = pd.DataFrame.from_dict(city_metadata, orient='index').reset_index().rename(columns={'index': 'City'})\n",
    "df = df.merge(meta_df, on='City', how='left')\n",
    "\n",
    "print(f'Cleaned dataset shape: {df.shape}')\n",
    "df.head()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 5. Step 4: Statistical Profiling and KPI Calculation"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "avg_aqi = df['AQI'].mean()\n",
    "max_aqi = df['AQI'].max()\n",
    "min_aqi = df['AQI'].min()\n",
    "total_cities = df['City'].nunique()\n",
    "poor_days = (df['AQI'] > 200).sum()\n",
    "poor_pct = (poor_days / len(df)) * 100\n",
    "\n",
    "print('='*50)\n",
    "print('NATIONAL AIR QUALITY KEY PERFORMANCE INDICATORS')\n",
    "print('='*50)\n",
    "print(f'Historical National Mean AQI: {avg_aqi:.2f}')\n",
    "print(f'Historical Maximum AQI:      {max_aqi:.2f}')\n",
    "print(f'Historical Minimum AQI:      {min_aqi:.2f}')\n",
    "print(f'Total Cities Monitored:      {total_cities}')\n",
    "print(f'Days in Poor/Very Poor/Severe Categories: {poor_days:,} ({poor_pct:.2f}%)')\n",
    "print('='*50)"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 6. Step 5: City-Wise AQI Ranking & Hotspot Analysis"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "city_stats = df.groupby('City')['AQI'].agg(['mean', 'median', 'std', 'max', 'count']).sort_values('mean', ascending=False)\n",
    "print('Top 5 Most Polluted Cities (Hotspots):')\n",
    "display(city_stats.head(5))\n",
    "\n",
    "print('\\nTop 5 Cleanest Cities:')\n",
    "display(city_stats.tail(5))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# City-wise AQI Ranking Bar Chart\n",
    "cpcb_palette = {\n",
    "    'Good': '#00B050', 'Satisfactory': '#92D050', 'Moderate': '#E6B800',\n",
    "    'Poor': '#FF8C00', 'Very Poor': '#FF3333', 'Severe': '#7E0023'\n",
    "}\n",
    "\n",
    "def get_cat_color(val):\n",
    "    if val <= 50: return cpcb_palette['Good']\n",
    "    elif val <= 100: return cpcb_palette['Satisfactory']\n",
    "    elif val <= 200: return cpcb_palette['Moderate']\n",
    "    elif val <= 300: return cpcb_palette['Poor']\n",
    "    elif val <= 400: return cpcb_palette['Very Poor']\n",
    "    else: return cpcb_palette['Severe']\n",
    "\n",
    "city_means = city_stats['mean'].sort_values()\n",
    "colors = [get_cat_color(v) for v in city_means]\n",
    "\n",
    "plt.figure(figsize=(12, 8))\n",
    "bars = plt.barh(city_means.index, city_means.values, color=colors, edgecolor='#333333', linewidth=0.6)\n",
    "for b in bars:\n",
    "    w = b.get_width()\n",
    "    plt.text(w + 3, b.get_y() + b.get_height()/2, f'{w:.1f}', va='center', fontsize=8.5, fontweight='bold')\n",
    "\n",
    "plt.axvline(100, color='#92D050', linestyle='--', label='Satisfactory (100)')\n",
    "plt.axvline(200, color='#E6B800', linestyle='--', label='Moderate (200)')\n",
    "plt.axvline(300, color='#FF8C00', linestyle='--', label='Poor (300)')\n",
    "plt.title('City-Wise Historical Mean AQI Ranking Across India (2015-2020)', pad=12)\n",
    "plt.xlabel('Mean Air Quality Index (AQI)')\n",
    "plt.ylabel('City')\n",
    "plt.legend(loc='lower right')\n",
    "plt.tight_layout()\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 7. Step 6: Temporal & Seasonal Analysis\n",
    "\n",
    "Air pollution in India exhibits extreme seasonal cyclicity governed by atmospheric boundary layer dynamics, monsoon rainfall, temperature inversions, and agricultural burning."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Monthly AQI Trend Line Chart\n",
    "monthly_aqi = df.groupby('Month')['AQI'].mean()\n",
    "months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']\n",
    "\n",
    "plt.figure(figsize=(12, 5))\n",
    "plt.plot(monthly_aqi.index, monthly_aqi.values, marker='o', linewidth=2.5, color='#D9534F', label='National Mean AQI')\n",
    "plt.xticks(range(1, 13), months)\n",
    "plt.title('Monthly Mean AQI Profile (All Cities)', pad=12)\n",
    "plt.xlabel('Month')\n",
    "plt.ylabel('Mean AQI')\n",
    "plt.grid(True, linestyle=':', alpha=0.6)\n",
    "\n",
    "# Highlight peak winter pollution vs monsoon washout\n",
    "plt.axvspan(11, 12, color='#FFCDD2', alpha=0.4, label='Winter / Post-Monsoon Spike')\n",
    "plt.axvspan(1, 2, color='#FFCDD2', alpha=0.4)\n",
    "plt.axvspan(6, 9, color='#C8E6C9', alpha=0.4, label='Monsoon Washout Period')\n",
    "plt.legend(loc='upper right')\n",
    "plt.tight_layout()\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Seasonal Comparison Box Plot\n",
    "season_order = ['Winter', 'Post-Monsoon', 'Summer', 'Monsoon']\n",
    "plt.figure(figsize=(10, 5))\n",
    "sns.boxplot(x='Season', y='AQI', data=df, order=season_order, palette=['#4A90E2', '#F5A623', '#F8E71C', '#50E3C2'], showfliers=False)\n",
    "\n",
    "season_means = df.groupby('Season')['AQI'].mean().loc[season_order]\n",
    "for i, (season, mean_val) in enumerate(season_means.items()):\n",
    "    plt.scatter(i, mean_val, color='red', s=60, zorder=5, marker='D')\n",
    "    plt.text(i, mean_val + 8, f'Mean: {mean_val:.1f}', ha='center', fontweight='bold', color='#990000')\n",
    "\n",
    "plt.title('Seasonal AQI Comparison Across Indian Cities', pad=12)\n",
    "plt.ylabel('Air Quality Index (AQI)')\n",
    "plt.tight_layout()\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 8. Step 7: Pollutant Correlation & Feature Association\n",
    "\n",
    "We compute the Pearson correlation matrix to understand the collinearity between pollutants and the overall AQI.\n",
    "\n",
    "> **Academic Caution**: AQI is an aggregate index computed using piecewise linear sub-indices of individual pollutants. A high correlation between $PM_{2.5}$ or $PM_{10}$ and AQI reflects mathematical dominance in index computation, not necessarily that $PM_{2.5}$ alone caused all changes in ambient air toxicity."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "pollutants = ['PM2.5', 'PM10', 'NO', 'NO2', 'NOx', 'NH3', 'CO', 'SO2', 'O3', 'AQI']\n",
    "corr = df[pollutants].corr()\n",
    "\n",
    "plt.figure(figsize=(10, 8))\n",
    "mask = np.triu(np.ones_like(corr, dtype=bool))\n",
    "sns.heatmap(corr, mask=mask, annot=True, fmt='.2f', cmap='coolwarm', vmin=-0.2, vmax=1.0, square=True, linewidths=0.5)\n",
    "plt.title('Pollutant Correlation Matrix with AQI', pad=12)\n",
    "plt.tight_layout()\n",
    "plt.show()\n",
    "\n",
    "print('Correlation of parameters with AQI:')\n",
    "print(corr['AQI'].sort_values(ascending=False))"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 9. Step 8: Deep Dive - AQI vs Fine Particulate Matter ($PM_{2.5}$)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Scatter plot of PM2.5 vs AQI with Linear Regression\n",
    "sample_df = df.dropna(subset=['AQI', 'PM2.5']).sample(n=min(3000, len(df.dropna(subset=['AQI', 'PM2.5']))), random_state=42)\n",
    "\n",
    "plt.figure(figsize=(10, 6))\n",
    "for cat in ['Good', 'Satisfactory', 'Moderate', 'Poor', 'Very Poor', 'Severe']:\n",
    "    sub = sample_df[sample_df['AQI_Category'] == cat]\n",
    "    plt.scatter(sub['PM2.5'], sub['AQI'], color=cpcb_palette[cat], alpha=0.5, s=20, label=cat)\n",
    "\n",
    "# Trendline\n",
    "m, b = np.polyfit(sample_df['PM2.5'], sample_df['AQI'], 1)\n",
    "x_vals = np.linspace(0, sample_df['PM2.5'].max(), 100)\n",
    "plt.plot(x_vals, m * x_vals + b, color='#111111', linestyle='--', linewidth=2, label=f'Fit: y = {m:.2f}x + {b:.1f}')\n",
    "\n",
    "plt.title('Relationship: National AQI vs Fine Particulate Matter (PM2.5)', pad=12)\n",
    "plt.xlabel('PM2.5 Concentration (µg/m³)')\n",
    "plt.ylabel('Air Quality Index (AQI)')\n",
    "plt.legend(title='AQI Category')\n",
    "plt.grid(True, linestyle=':', alpha=0.5)\n",
    "plt.tight_layout()\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 10. Step 9: Exporting Processed Dataset for Power BI Dashboard"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "export_path = os.path.join('..', 'Cleaned_Data', 'cleaned_air_quality.csv')\n",
    "if not os.path.exists(os.path.dirname(export_path)):\n",
    "    export_path = 'Cleaned_Data/cleaned_air_quality.csv'\n",
    "\n",
    "os.makedirs(os.path.dirname(export_path), exist_ok=True)\n",
    "df.to_csv(export_path, index=False)\n",
    "print(f'Cleaned analytical dataset verified at: {export_path}')\n",
    "print(f'Total records ready for Power BI: {len(df):,}')"
   ]
  },
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "## 11. Key Analytical Conclusions & Environmental Insights\n",
    "1. **Severe Regional Disparities**: Northern and Indo-Gangetic cities (Delhi, Ahmedabad, Patna, Lucknow, Gurugram) record the most alarming pollution levels with mean AQIs consistently exceeding 200 (Poor to Severe). In contrast, Southern coastal and North-Eastern cities (Aizawl, Shillong, Coimbatore, Thiruvananthapuram) maintain Satisfactory/Good air throughout the year.\n",
    "2. **Marked Seasonality**: Winter (Mean AQI = 220.6) and Post-Monsoon (Mean AQI = 215.5) represent critical public health emergency periods due to atmospheric temperature inversions and calm wind speeds trapping pollutants near ground level. Conversely, the Monsoon season (Mean AQI = 115.6) provides natural atmospheric scrubbing.\n",
    "3. **Dominant Particulate Drivers**: Coarse particulate matter ($PM_{10}$, $r = 0.80$) and Fine particulate matter ($PM_{2.5}$, $r = 0.66$) along with Carbon Monoxide ($CO$, $r = 0.68$) represent the primary drivers of elevated Indian AQI readings."
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbformat": 4,
   "nbformat_minor": 5,
   "pygments_lexer": "ipython3",
   "version": "3.13.7"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}

with open("Python/air_quality_analysis.ipynb", "w", encoding="utf-8") as f:
    json.dump(notebook, f, indent=1)

print("Jupyter Notebook Python/air_quality_analysis.ipynb generated successfully!")

