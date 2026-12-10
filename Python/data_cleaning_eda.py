"""
Air Quality Intelligence - Data Cleaning and Preprocessing Pipeline
Author: Air Quality Intelligence Project
Dataset: CPCB / India Air Quality Data (2015-2020)
"""

import os
import pandas as pd
import numpy as np

def clean_air_quality_data(input_path="Dataset/city_day.csv", output_path="Cleaned_Data/cleaned_air_quality.csv"):
    print("=" * 60)
    print("STEP 1: LOADING RAW DATASET")
    print("=" * 60)
    
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input file not found at: {input_path}")
        
    df = pd.read_csv(input_path)
    total_raw_rows = len(df)
    print(f"Total raw records loaded: {total_raw_rows:,}")
    print(f"Initial columns ({len(df.columns)}): {list(df.columns)}")
    
    print("\n" + "=" * 60)
    print("STEP 2: DATA INSPECTION & MISSING VALUE AUDIT")
    print("=" * 60)
    missing_summary = df.isnull().sum()
    missing_pct = (missing_summary / total_raw_rows) * 100
    missing_audit = pd.DataFrame({"Missing_Count": missing_summary, "Missing_Percentage": missing_pct.round(2)})
    print(missing_audit[missing_audit["Missing_Count"] > 0])
    
    print("\n" + "=" * 60)
    print("STEP 3: CLEANING & FILTERING")
    print("=" * 60)
    
    # 1. Date conversion
    df["Date"] = pd.to_datetime(df["Date"])
    print(f"Date range: {df['Date'].min().strftime('%Y-%m-%d')} to {df['Date'].max().strftime('%Y-%m-%d')}")
    
    # 2. Check and remove duplicates
    dups = df.duplicated().sum()
    print(f"Duplicate records found: {dups}")
    if dups > 0:
        df = df.drop_duplicates()
        
    # 3. Handle Missing AQI values
    # In accordance with project requirements: Exclude rows without AQI for index analysis
    missing_aqi_count = df["AQI"].isnull().sum()
    print(f"Rows missing target AQI: {missing_aqi_count:,} ({missing_aqi_count/total_raw_rows*100:.2f}%)")
    df_clean = df.dropna(subset=["AQI"]).copy()
    print(f"Records retained after dropping missing AQI: {len(df_clean):,}")
    
    # NOTE ON POLLUTANTS:
    # Important: Do NOT replace missing pollutant readings with zero! 
    # Zero implies clean air without pollutant presence, whereas missing implies sensor downtime/absence.
    # Missing values are preserved as NaN for statistical validity.
    
    print("\n" + "=" * 60)
    print("STEP 4: FEATURE ENGINEERING & GEOGRAPHIC METADATA")
    print("=" * 60)
    
    # Temporal Features
    df_clean["Year"] = df_clean["Date"].dt.year
    df_clean["Month"] = df_clean["Date"].dt.month
    df_clean["Month_Name"] = df_clean["Date"].dt.strftime("%b")
    df_clean["Day"] = df_clean["Date"].dt.day
    df_clean["Day_of_Week"] = df_clean["Date"].dt.strftime("%A")
    df_clean["Is_Weekend"] = df_clean["Date"].dt.dayofweek.isin([5, 6]).astype(int)
    
    # Indian Seasons according to IMD classification:
    # Winter: Dec, Jan, Feb
    # Summer / Pre-Monsoon: Mar, Apr, May
    # Monsoon: Jun, Jul, Aug, Sep
    # Post-Monsoon / Autumn: Oct, Nov
    def assign_season(month):
        if month in [12, 1, 2]:
            return "Winter"
        elif month in [3, 4, 5]:
            return "Summer"
        elif month in [6, 7, 8, 9]:
            return "Monsoon"
        else:
            return "Post-Monsoon"
            
    df_clean["Season"] = df_clean["Month"].apply(assign_season)
    
    # Indian National Air Quality Index (NAQI) Classification:
    # 0 - 50: Good
    # 51 - 100: Satisfactory
    # 101 - 200: Moderate
    # 201 - 300: Poor
    # 301 - 400: Very Poor
    # 401 - 500+: Severe
    def categorize_aqi(aqi):
        if aqi <= 50:
            return "Good"
        elif aqi <= 100:
            return "Satisfactory"
        elif aqi <= 200:
            return "Moderate"
        elif aqi <= 300:
            return "Poor"
        elif aqi <= 400:
            return "Very Poor"
        else:
            return "Severe"
            
    df_clean["AQI_Category"] = df_clean["AQI"].apply(categorize_aqi)
    
    # AQI Category Severity Order (for Power BI sorting)
    category_order = {
        "Good": 1,
        "Satisfactory": 2,
        "Moderate": 3,
        "Poor": 4,
        "Very Poor": 5,
        "Severe": 6
    }
    df_clean["AQI_Severity_Rank"] = df_clean["AQI_Category"].map(category_order)
    
    # Official CPCB Color Codes & Health Advisories
    cpcb_colors = {
        "Good": "#00B050",          # Green
        "Satisfactory": "#92D050",  # Light Green
        "Moderate": "#FFFF00",      # Yellow
        "Poor": "#FFC000",          # Orange
        "Very Poor": "#FF0000",     # Red
        "Severe": "#7E0023"         # Maroon / Dark Red
    }
    df_clean["AQI_Color"] = df_clean["AQI_Category"].map(cpcb_colors)
    
    health_advisories = {
        "Good": "Minimal impact. Air quality is considered satisfactory, and air pollution poses little or no risk.",
        "Satisfactory": "Minor breathing discomfort to sensitive people, including children and older adults with asthma.",
        "Moderate": "Breathing discomfort to people with lung disease such as asthma, and discomfort to people with heart disease.",
        "Poor": "Breathing discomfort to most people on prolonged exposure. Sensitive groups should limit outdoor exertion.",
        "Very Poor": "Respiratory illness on prolonged exposure. Significant increase in health symptoms across the population.",
        "Severe": "Healthy people may experience reduced endurance in activities; serious aggravation of heart and lung disease."
    }
    df_clean["Health_Advisory"] = df_clean["AQI_Category"].map(health_advisories)
    
    # Comprehensive City Geospatial & Regional Mapping for all 26 cities
    city_metadata = {
        "Ahmedabad": {"State": "Gujarat", "Region": "West", "Latitude": 23.0225, "Longitude": 72.5714},
        "Aizawl": {"State": "Mizoram", "Region": "North East", "Latitude": 23.7271, "Longitude": 92.7176},
        "Amaravati": {"State": "Andhra Pradesh", "Region": "South", "Latitude": 16.5417, "Longitude": 80.5158},
        "Amritsar": {"State": "Punjab", "Region": "North", "Latitude": 31.6340, "Longitude": 74.8723},
        "Bengaluru": {"State": "Karnataka", "Region": "South", "Latitude": 12.9716, "Longitude": 77.5946},
        "Bhopal": {"State": "Madhya Pradesh", "Region": "Central", "Latitude": 23.2599, "Longitude": 77.4126},
        "Brajrajnagar": {"State": "Odisha", "Region": "East", "Latitude": 21.8247, "Longitude": 83.9189},
        "Chandigarh": {"State": "Chandigarh", "Region": "North", "Latitude": 30.7333, "Longitude": 76.7794},
        "Chennai": {"State": "Tamil Nadu", "Region": "South", "Latitude": 13.0827, "Longitude": 80.2707},
        "Coimbatore": {"State": "Tamil Nadu", "Region": "South", "Latitude": 11.0168, "Longitude": 76.9558},
        "Delhi": {"State": "Delhi", "Region": "North", "Latitude": 28.6139, "Longitude": 77.2090},
        "Ernakulam": {"State": "Kerala", "Region": "South", "Latitude": 9.9816, "Longitude": 76.2999},
        "Gurugram": {"State": "Haryana", "Region": "North", "Latitude": 28.4595, "Longitude": 77.0266},
        "Guwahati": {"State": "Assam", "Region": "North East", "Latitude": 26.1445, "Longitude": 91.7362},
        "Hyderabad": {"State": "Telangana", "Region": "South", "Latitude": 17.3850, "Longitude": 78.4867},
        "Jaipur": {"State": "Rajasthan", "Region": "North", "Latitude": 26.9124, "Longitude": 75.7873},
        "Jorapokhar": {"State": "Jharkhand", "Region": "East", "Latitude": 23.7000, "Longitude": 86.4167},
        "Kochi": {"State": "Kerala", "Region": "South", "Latitude": 9.9312, "Longitude": 76.2673},
        "Kolkata": {"State": "West Bengal", "Region": "East", "Latitude": 22.5726, "Longitude": 88.3639},
        "Lucknow": {"State": "Uttar Pradesh", "Region": "North", "Latitude": 26.8467, "Longitude": 80.9462},
        "Mumbai": {"State": "Maharashtra", "Region": "West", "Latitude": 19.0760, "Longitude": 72.8777},
        "Patna": {"State": "Bihar", "Region": "East", "Latitude": 25.5941, "Longitude": 85.1376},
        "Shillong": {"State": "Meghalaya", "Region": "North East", "Latitude": 25.5788, "Longitude": 91.8933},
        "Talcher": {"State": "Odisha", "Region": "East", "Latitude": 20.9509, "Longitude": 85.2166},
        "Thiruvananthapuram": {"State": "Kerala", "Region": "South", "Latitude": 8.5241, "Longitude": 76.9366},
        "Visakhapatnam": {"State": "Andhra Pradesh", "Region": "South", "Latitude": 17.6868, "Longitude": 83.2185}
    }
    
    meta_df = pd.DataFrame.from_dict(city_metadata, orient="index").reset_index()
    meta_df.rename(columns={"index": "City"}, inplace=True)
    
    df_clean = df_clean.merge(meta_df, on="City", how="left")
    
    # Flag recommended focus cities
    focus_cities = ["Bengaluru", "Delhi", "Mumbai", "Chennai", "Hyderabad", "Kolkata", "Ahmedabad", "Lucknow", "Jaipur", "Patna"]
    df_clean["Is_Focus_City"] = df_clean["City"].apply(lambda c: "Yes" if c in focus_cities else "No")
    
    # Calculate PM2.5 / PM10 ratio where both are present (indicates combustion vs dust dominance)
    df_clean["PM_Ratio"] = (df_clean["PM2.5"] / df_clean["PM10"]).round(3)
    
    print(f"Cleaned columns ({len(df_clean.columns)}): {list(df_clean.columns)}")
    
    print("\n" + "=" * 60)
    print("STEP 5: EXPORT CLEANED DATASET")
    print("=" * 60)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df_clean.to_csv(output_path, index=False)
    print(f"Cleaned dataset saved successfully to: {output_path}")
    print(f"Total rows: {len(df_clean):,}, Total columns: {len(df_clean.columns)}")
    
    # Summary of exclusions
    summary_txt = f"""Data Cleaning Summary:
- Original Records: {total_raw_rows:,}
- Rows Excluded (Missing AQI): {missing_aqi_count:,} ({missing_aqi_count/total_raw_rows*100:.2f}%)
- Valid Processed Records: {len(df_clean):,}
- Total Monitored Cities: {df_clean['City'].nunique()}
- Date Coverage: {df_clean['Date'].min().strftime('%Y-%m-%d')} to {df_clean['Date'].max().strftime('%Y-%m-%d')}
"""
    print("\n" + summary_txt)
    return df_clean

if __name__ == "__main__":
    clean_air_quality_data()

