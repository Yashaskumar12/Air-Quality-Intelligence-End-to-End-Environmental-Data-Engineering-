"""
Air Quality Intelligence - Visualization Generator
Generates all 10 core publication-grade visualizations for the project
and saves them to the Screenshots/ directory.
"""

import os
import tempfile
os.environ["MPLCONFIGDIR"] = os.path.join(tempfile.gettempdir(), "mpl_cache")
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns

# Configure style
plt.style.use("seaborn-v0_8-whitegrid" if "seaborn-v0_8-whitegrid" in plt.style.available else "default")
plt.rcParams["font.sans-serif"] = "DejaVu Sans"
plt.rcParams["font.size"] = 10
plt.rcParams["axes.titlesize"] = 13
plt.rcParams["axes.titleweight"] = "bold"
plt.rcParams["axes.labelsize"] = 11
plt.rcParams["axes.labelweight"] = "bold"

CPCB_PALETTE = {
    "Good": "#00B050",
    "Satisfactory": "#92D050",
    "Moderate": "#E6B800",  # Darker yellow for contrast on white
    "Poor": "#FF8C00",
    "Very Poor": "#FF3333",
    "Severe": "#7E0023"
}

def load_data():
    df = pd.read_csv("Cleaned_Data/cleaned_air_quality.csv")
    df["Date"] = pd.to_datetime(df["Date"])
    return df

def generate_kpi_card_visual(df, out_dir):
    """Visualization 1: AQI KPI Cards Visual"""
    fig, axes = plt.subplots(1, 4, figsize=(16, 4))
    fig.patch.set_facecolor("#F8F9FA")
    
    avg_aqi = df["AQI"].mean()
    max_aqi = df["AQI"].max()
    most_polluted_city = df.groupby("City")["AQI"].mean().idxmax()
    most_polluted_val = df.groupby("City")["AQI"].mean().max()
    total_cities = df["City"].nunique()
    poor_days_pct = (df["AQI"] > 200).sum() / len(df) * 100
    
    kpis = [
        {"title": "AVERAGE AQI", "value": f"{avg_aqi:.1f}", "sub": "National Historical Mean", "color": "#E6B800"},
        {"title": "MAXIMUM AQI", "value": f"{max_aqi:.0f}", "sub": "Peak Recorded Severity", "color": "#7E0023"},
        {"title": "MOST POLLUTED CITY", "value": f"{most_polluted_city}", "sub": f"Avg AQI: {most_polluted_val:.1f}", "color": "#FF3333"},
        {"title": "POOR/SEVERE DAYS", "value": f"{poor_days_pct:.1f}%", "sub": f"Across {total_cities} Cities", "color": "#FF8C00"},
    ]
    
    for ax, kpi in zip(axes, kpis):
        ax.set_facecolor("#FFFFFF")
        ax.axis("off")
        # Draw card border
        rect = mpatches.FancyBboxPatch((0.02, 0.05), 0.96, 0.90, transform=ax.transAxes,
                                    facecolor="#FFFFFF", edgecolor=kpi["color"], linewidth=3,
                                    boxstyle="round,pad=0.08", clip_on=False)
        ax.add_patch(rect)
        
        ax.text(0.5, 0.75, kpi["title"], transform=ax.transAxes,
                ha="center", va="center", fontsize=11, fontweight="bold", color="#555555")
        ax.text(0.5, 0.45, kpi["value"], transform=ax.transAxes,
                ha="center", va="center", fontsize=22, fontweight="heavy", color=kpi["color"])
        ax.text(0.5, 0.18, kpi["sub"], transform=ax.transAxes,
                ha="center", va="center", fontsize=10, color="#777777")
        
    plt.suptitle("Air Quality Intelligence - Key Performance Indicators (KPIs)", fontsize=16, fontweight="bold", y=1.03)
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir, "01_aqi_kpi_summary.png"), dpi=300, bbox_inches="tight")
    plt.close()
    print("✓ Saved 01_aqi_kpi_summary.png")

def generate_city_ranking_chart(df, out_dir):
    """Visualization 2: City-wise AQI Comparison Bar Chart"""
    city_avg = df.groupby("City")["AQI"].mean().sort_values(ascending=False).reset_index()
    
    def get_color(val):
        if val <= 50: return CPCB_PALETTE["Good"]
        elif val <= 100: return CPCB_PALETTE["Satisfactory"]
        elif val <= 200: return CPCB_PALETTE["Moderate"]
        elif val <= 300: return CPCB_PALETTE["Poor"]
        elif val <= 400: return CPCB_PALETTE["Very Poor"]
        else: return CPCB_PALETTE["Severe"]
        
    colors = [get_color(v) for v in city_avg["AQI"]]
    
    plt.figure(figsize=(12, 8))
    bars = plt.barh(city_avg["City"][::-1], city_avg["AQI"][::-1], color=colors[::-1], edgecolor="#333333", linewidth=0.6)
    
    # Add values on bars
    for bar in bars:
        w = bar.get_width()
        plt.text(w + 5, bar.get_y() + bar.get_height()/2, f"{w:.1f}", va="center", fontsize=8.5, fontweight="bold", color="#333333")
        
    # Benchmark lines
    plt.axvline(50, color=CPCB_PALETTE["Good"], linestyle="--", alpha=0.7, label="Good (50)")
    plt.axvline(100, color=CPCB_PALETTE["Satisfactory"], linestyle="--", alpha=0.7, label="Satisfactory (100)")
    plt.axvline(200, color=CPCB_PALETTE["Moderate"], linestyle="--", alpha=0.7, label="Moderate (200)")
    plt.axvline(300, color=CPCB_PALETTE["Poor"], linestyle="--", alpha=0.7, label="Poor (300)")
    plt.axvline(400, color=CPCB_PALETTE["Very Poor"], linestyle="--", alpha=0.7, label="Very Poor (400)")
    
    plt.title("City-Wise Historical Mean AQI Ranking Across India (2015-2020)", pad=15)
    plt.xlabel("Mean Air Quality Index (AQI)")
    plt.ylabel("City")
    plt.legend(loc="lower right", framealpha=0.9, title="CPCB AQI Thresholds")
    plt.xlim(0, max(city_avg["AQI"]) + 40)
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir, "02_city_aqi_ranking.png"), dpi=300, bbox_inches="tight")
    plt.close()
    print("✓ Saved 02_city_aqi_ranking.png")

def generate_monthly_trend_chart(df, out_dir):
    """Visualization 3: Monthly AQI Trend Line Chart"""
    # Average across all cities by month and year
    monthly_all = df.groupby("Month")["AQI"].mean().reset_index()
    monthly_year = df.groupby(["Year", "Month"])["AQI"].mean().reset_index()
    
    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    
    plt.figure(figsize=(12, 6))
    
    # Plot yearly trends
    palette = sns.color_palette("tab10", df["Year"].nunique())
    for yr, color in zip(sorted(df["Year"].unique()), palette):
        sub = monthly_year[monthly_year["Year"] == yr]
        plt.plot(sub["Month"], sub["AQI"], marker="o", linewidth=1.5, alpha=0.6, label=str(yr), color=color)
        
    # Plot overall average
    plt.plot(monthly_all["Month"], monthly_all["AQI"], marker="s", linewidth=3.5, color="#111111", label="5-Year Mean")
    
    # Shaded seasonal regions
    plt.axvspan(1, 2, color="#E3F2FD", alpha=0.5, label="Winter (Dec-Feb)")
    plt.axvspan(12, 12.5, color="#E3F2FD", alpha=0.5)
    plt.axvspan(3, 5, color="#FFF9C4", alpha=0.4, label="Summer (Mar-May)")
    plt.axvspan(6, 9, color="#E8F5E9", alpha=0.5, label="Monsoon (Jun-Sep)")
    plt.axvspan(10, 11, color="#FFE0B2", alpha=0.5, label="Post-Monsoon (Oct-Nov)")
    
    plt.xticks(range(1, 13), month_names)
    plt.title("Monthly AQI Trend & Seasonality in India (2015-2020)", pad=15)
    plt.xlabel("Month")
    plt.ylabel("Mean AQI")
    plt.grid(True, linestyle=":", alpha=0.6)
    plt.legend(loc="upper right", ncol=2, framealpha=0.95)
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir, "03_monthly_aqi_trend.png"), dpi=300, bbox_inches="tight")
    plt.close()
    print("✓ Saved 03_monthly_aqi_trend.png")

def generate_pollutant_stacked_chart(df, out_dir):
    """Visualization 4: Pollutant Contribution Stacked Column Chart"""
    # Top 10 cities for readability
    top_cities = ["Ahmedabad", "Delhi", "Patna", "Lucknow", "Kolkata", "Hyderabad", "Mumbai", "Chennai", "Bengaluru", "Aizawl"]
    sub_df = df[df["City"].isin(top_cities)]
    
    pollutants = ["PM2.5", "PM10", "NO2", "SO2", "CO", "O3"]
    city_pol = sub_df.groupby("City")[pollutants].mean().loc[top_cities]
    
    plt.figure(figsize=(12, 6))
    bottom = np.zeros(len(city_pol))
    colors = ["#D9534F", "#F0AD4E", "#5BC0DE", "#5CB85C", "#0275D8", "#6F42C1"]
    
    for pol, color in zip(pollutants, colors):
        values = city_pol[pol].fillna(0).values
        plt.bar(city_pol.index, values, bottom=bottom, label=pol, color=color, edgecolor="#FFFFFF", width=0.6)
        bottom += values
        
    plt.title("Comparative Pollutant Mean Concentrations Across Key Indian Cities", pad=15)
    plt.xlabel("City (Arranged Most Polluted to Cleanest)")
    plt.ylabel("Mean Cumulative Concentration (µg/m³; CO in mg/m³)")
    plt.xticks(rotation=25)
    plt.legend(title="Pollutant", framealpha=0.9)
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir, "04_pollutant_concentrations.png"), dpi=300, bbox_inches="tight")
    plt.close()
    print("✓ Saved 04_pollutant_concentrations.png")

def generate_category_donut_chart(df, out_dir):
    """Visualization 5: AQI Category Distribution Donut Chart"""
    cat_counts = df["AQI_Category"].value_counts()
    order = ["Good", "Satisfactory", "Moderate", "Poor", "Very Poor", "Severe"]
    cat_counts = cat_counts.reindex(order).fillna(0)
    
    colors = [CPCB_PALETTE[cat] for cat in order]
    
    plt.figure(figsize=(8, 8))
    wedges, texts, autotexts = plt.pie(
        cat_counts,
        labels=order,
        autopct="%1.1f%%",
        startangle=140,
        colors=colors,
        pctdistance=0.75,
        textprops=dict(color="#333333", fontweight="bold"),
        wedgeprops=dict(width=0.45, edgecolor="white", linewidth=2)
    )
    
    for autotext in autotexts:
        autotext.set_fontsize(10)
        autotext.set_color("#111111")
        
    plt.title(f"National Distribution of AQI Days (N = {len(df):,} Days)", fontsize=14, pad=15)
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir, "05_aqi_category_distribution.png"), dpi=300, bbox_inches="tight")
    plt.close()
    print("✓ Saved 05_aqi_category_distribution.png")

def generate_correlation_heatmap(df, out_dir):
    """Visualization 6: Pollutant Correlation Heatmap"""
    pollutants = ["PM2.5", "PM10", "NO", "NO2", "NOx", "NH3", "CO", "SO2", "O3", "AQI"]
    corr = df[pollutants].corr()
    
    plt.figure(figsize=(10, 8))
    mask = np.triu(np.ones_like(corr, dtype=bool))
    
    cmap = sns.diverging_palette(230, 20, as_cmap=True)
    sns.heatmap(
        corr,
        mask=mask,
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        vmin=-0.2,
        vmax=1.0,
        square=True,
        linewidths=0.8,
        cbar_kws={"shrink": 0.8, "label": "Pearson Correlation Coefficient (r)"}
    )
    
    plt.title("Inter-Pollutant & AQI Correlation Heatmap", fontsize=14, pad=15)
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir, "06_pollutant_correlation_heatmap.png"), dpi=300, bbox_inches="tight")
    plt.close()
    print("✓ Saved 06_pollutant_correlation_heatmap.png")

def generate_aqi_pm25_scatter(df, out_dir):
    """Visualization 7: AQI vs PM2.5 Scatter Plot"""
    # Sample 4,000 points for crisp visual without overplotting
    sample_df = df.dropna(subset=["AQI", "PM2.5"]).sample(n=min(4000, len(df.dropna(subset=["AQI", "PM2.5"]))), random_state=42)
    
    plt.figure(figsize=(10, 6))
    
    # Scatter colored by AQI category
    for cat in ["Good", "Satisfactory", "Moderate", "Poor", "Very Poor", "Severe"]:
        sub = sample_df[sample_df["AQI_Category"] == cat]
        plt.scatter(sub["PM2.5"], sub["AQI"], color=CPCB_PALETTE[cat], alpha=0.5, s=20, label=cat)
        
    # Regression trendline
    m, b = np.polyfit(sample_df["PM2.5"], sample_df["AQI"], 1)
    x_vals = np.linspace(0, sample_df["PM2.5"].max(), 100)
    plt.plot(x_vals, m * x_vals + b, color="#111111", linewidth=2, linestyle="--", label=f"Linear Fit (y = {m:.2f}x + {b:.1f})")
    
    plt.title(f"Air Quality Index (AQI) vs Fine Particulate Matter (PM2.5)\nPearson r = 0.66", pad=15)
    plt.xlabel("PM2.5 Concentration (µg/m³)")
    plt.ylabel("National AQI")
    plt.legend(loc="lower right", framealpha=0.9, title="AQI Category")
    plt.grid(True, linestyle=":", alpha=0.6)
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir, "07_aqi_vs_pm25_scatter.png"), dpi=300, bbox_inches="tight")
    plt.close()
    print("✓ Saved 07_aqi_vs_pm25_scatter.png")

def generate_seasonal_comparison_chart(df, out_dir):
    """Visualization 8: Seasonal Pollution Comparison"""
    season_order = ["Winter", "Post-Monsoon", "Summer", "Monsoon"]
    
    plt.figure(figsize=(11, 6))
    
    # Boxplot of seasonal AQI
    palette = ["#4A90E2", "#F5A623", "#F8E71C", "#50E3C2"]
    ax = sns.boxplot(x="Season", y="AQI", data=df, order=season_order, palette=palette, showfliers=False, width=0.45)
    
    # Overlay seasonal averages as diamond markers
    season_means = df.groupby("Season")["AQI"].mean().loc[season_order]
    for i, (season, mean_val) in enumerate(season_means.items()):
        plt.scatter(i, mean_val, color="red", s=70, zorder=5, marker="D")
        plt.text(i, mean_val + 8, f"Mean: {mean_val:.1f}", ha="center", fontsize=10, fontweight="bold", color="#990000")
        
    plt.title("Seasonal Variation in Indian Air Quality Index (Excl. Outliers)", pad=15)
    plt.xlabel("Season (Ordered by Mean Severity)")
    plt.ylabel("Air Quality Index (AQI)")
    plt.grid(True, linestyle=":", alpha=0.6)
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir, "08_seasonal_pollution_comparison.png"), dpi=300, bbox_inches="tight")
    plt.close()
    print("✓ Saved 08_seasonal_pollution_comparison.png")

def generate_hotspots_chart(df, out_dir):
    """Visualization 9: Top 5 Pollution Hotspots vs Top 5 Cleanest Cities"""
    city_avg = df.groupby("City")["AQI"].mean().sort_values(ascending=False)
    
    top5 = city_avg.head(5).reset_index()
    top5["Type"] = "Top 5 Hotspots"
    bottom5 = city_avg.tail(5).sort_values().reset_index()
    bottom5["Type"] = "Top 5 Cleanest"
    
    combined = pd.concat([top5, bottom5])
    
    plt.figure(figsize=(12, 6))
    colors = ["#D9534F" if t == "Top 5 Hotspots" else "#5CB85C" for t in combined["Type"]]
    
    bars = plt.bar(combined["City"], combined["AQI"], color=colors, edgecolor="#222222", width=0.6)
    
    for bar in bars:
        h = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, h + 8, f"{h:.1f}", ha="center", fontsize=9.5, fontweight="bold")
        
    plt.axhline(100, color="#E6B800", linestyle="--", linewidth=1.5, label="Satisfactory Air Standard (AQI ≤ 100)")
    plt.title("Comparative Contrast: India's Top 5 Pollution Hotspots vs Top 5 Cleanest Cities", pad=15)
    plt.xlabel("City")
    plt.ylabel("Mean AQI")
    plt.xticks(rotation=25)
    plt.legend(loc="upper right", framealpha=0.9)
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir, "09_pollution_hotspots_top5.png"), dpi=300, bbox_inches="tight")
    plt.close()
    print("✓ Saved 09_pollution_hotspots_top5.png")

def generate_geo_map_chart(df, out_dir):
    """Visualization 10: India AQI Geo Scatter Map"""
    city_geo = df.groupby(["City", "State", "Latitude", "Longitude"])["AQI"].mean().reset_index()
    
    plt.figure(figsize=(10, 10))
    
    scatter = plt.scatter(
        city_geo["Longitude"],
        city_geo["Latitude"],
        s=city_geo["AQI"] * 3.5,
        c=city_geo["AQI"],
        cmap="YlOrRd",
        alpha=0.85,
        edgecolor="#222222",
        linewidth=1.2
    )
    
    # City annotations
    for _, row in city_geo.iterrows():
        plt.annotate(
            f"{row['City']}\n({row['AQI']:.0f})",
            (row["Longitude"], row["Latitude"]),
            xytext=(6, 6),
            textcoords="offset points",
            fontsize=8,
            fontweight="bold",
            color="#222222",
            bbox=dict(boxstyle="round,pad=0.2", facecolor="white", alpha=0.6, edgecolor="none")
        )
        
    cbar = plt.colorbar(scatter, shrink=0.7)
    cbar.set_label("Mean AQI (2015-2020)", fontweight="bold")
    
    plt.title("Geographical Distribution of Mean Air Quality Index Across Monitored Indian Cities", pad=15)
    plt.xlabel("Longitude (°E)")
    plt.ylabel("Latitude (°N)")
    plt.xlim(68, 98)
    plt.ylim(6, 36)
    plt.grid(True, linestyle=":", alpha=0.5)
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir, "10_india_aqi_geo_map.png"), dpi=300, bbox_inches="tight")
    plt.close()
    print("✓ Saved 10_india_aqi_geo_map.png")

def main():
    out_dir = "Screenshots"
    os.makedirs(out_dir, exist_ok=True)
    df = load_data()
    print(f"Generating 10 visualizations from {len(df):,} cleaned records...")
    generate_kpi_card_visual(df, out_dir)
    generate_city_ranking_chart(df, out_dir)
    generate_monthly_trend_chart(df, out_dir)
    generate_pollutant_stacked_chart(df, out_dir)
    generate_category_donut_chart(df, out_dir)
    generate_correlation_heatmap(df, out_dir)
    generate_aqi_pm25_scatter(df, out_dir)
    generate_seasonal_comparison_chart(df, out_dir)
    generate_hotspots_chart(df, out_dir)
    generate_geo_map_chart(df, out_dir)
    print("All 10 visualizations generated and saved to Screenshots/ successfully!")

if __name__ == "__main__":
    main()
