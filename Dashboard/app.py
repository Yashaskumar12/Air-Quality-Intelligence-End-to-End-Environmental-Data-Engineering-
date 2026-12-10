"""
Air Quality Intelligence - Interactive Dashboard
Interactive Web Dashboard built with Streamlit
Mirrors the Power BI Dashboard design for instant exploration
"""

import os
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="Air Quality Intelligence Dashboard",
    page_icon="🌫️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.2rem;
        font-weight: 800;
        color: #1E3A8A;
        margin-bottom: 0px;
    }
    .sub-header {
        font-size: 1.05rem;
        color: #4B5563;
        margin-bottom: 20px;
    }
    .kpi-card {
        background-color: #FFFFFF;
        border-radius: 10px;
        padding: 16px 20px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
        border-top: 5px solid #3B82F6;
        text-align: center;
    }
    .kpi-title {
        font-size: 0.85rem;
        font-weight: 700;
        color: #6B7280;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    .kpi-value {
        font-size: 1.8rem;
        font-weight: 800;
        margin: 6px 0;
    }
    .kpi-sub {
        font-size: 0.8rem;
        color: #9CA3AF;
    }
    .advisory-box {
        padding: 14px 18px;
        border-radius: 8px;
        margin: 15px 0 25px 0;
        font-size: 0.95rem;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    csv_path = "Cleaned_Data/cleaned_air_quality.csv"
    if not os.path.exists(csv_path):
        csv_path = os.path.join("..", "Cleaned_Data", "cleaned_air_quality.csv")
    df = pd.read_csv(csv_path)
    df["Date"] = pd.to_datetime(df["Date"])
    return df

try:
    df = load_data()
except Exception as e:
    st.error(f"Error loading dataset: {e}. Please ensure data cleaning script has been executed.")
    st.stop()

# SIDEBAR CONTROLS
st.sidebar.image("https://img.icons8.com/color/96/air-quality.png", width=70)
st.sidebar.title("🎛️ Dashboard Controls")
st.sidebar.markdown("Filter and drill down into the air quality telemetry across Indian cities.")

# City Filter
all_cities = sorted(df["City"].unique())
default_cities = ["Delhi", "Bengaluru", "Mumbai", "Chennai", "Kolkata", "Hyderabad", "Ahmedabad", "Lucknow"]
selected_cities = st.sidebar.multiselect(
    "Select Cities:",
    options=all_cities,
    default=[c for c in default_cities if c in all_cities]
)

if not selected_cities:
    selected_cities = all_cities

# Year Filter
years = sorted(df["Year"].unique())
selected_years = st.sidebar.slider(
    "Select Year Range:",
    min_value=int(min(years)),
    max_value=int(max(years)),
    value=(int(min(years)), int(max(years)))
)

# Season Filter
seasons = ["All", "Winter", "Summer", "Monsoon", "Post-Monsoon"]
selected_season = st.sidebar.selectbox("Select Season:", seasons)

# AQI Category Filter
categories = ["All", "Good", "Satisfactory", "Moderate", "Poor", "Very Poor", "Severe"]
selected_category = st.sidebar.selectbox("Select AQI Severity:", categories)

# Apply Filters
filtered_df = df[
    (df["City"].isin(selected_cities)) &
    (df["Year"] >= selected_years[0]) &
    (df["Year"] <= selected_years[1])
].copy()

if selected_season != "All":
    filtered_df = filtered_df[filtered_df["Season"] == selected_season]

if selected_category != "All":
    filtered_df = filtered_df[filtered_df["AQI_Category"] == selected_category]

# MAIN HEADER
st.markdown("<div class='main-header'>🌫️ Air Quality Intelligence Dashboard</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-header'>Interactive Environmental Analytics, Pollution Hotspots & Criteria Pollutant Disparities Across India (2015–2020)</div>", unsafe_allow_html=True)

# TOP KPI CARDS
col1, col2, col3, col4, col5 = st.columns(5)

avg_aqi = filtered_df["AQI"].mean() if not filtered_df.empty else 0
max_aqi = filtered_df["AQI"].max() if not filtered_df.empty else 0
n_cities = filtered_df["City"].nunique()
poor_pct = ((filtered_df["AQI"] > 200).sum() / len(filtered_df) * 100) if not filtered_df.empty else 0

if not filtered_df.empty:
    most_polluted = filtered_df.groupby("City")["AQI"].mean().idxmax()
    cleanest = filtered_df.groupby("City")["AQI"].mean().idxmin()
else:
    most_polluted = "N/A"
    cleanest = "N/A"

with col1:
    st.markdown(f"""
    <div class='kpi-card' style='border-top-color: #3B82F6;'>
        <div class='kpi-title'>Average AQI</div>
        <div class='kpi-value' style='color: #1E3A8A;'>{avg_aqi:.1f}</div>
        <div class='kpi-sub'>Benchmark: ≤100 (Safe)</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class='kpi-card' style='border-top-color: #EF4444;'>
        <div class='kpi-title'>Peak AQI</div>
        <div class='kpi-value' style='color: #B91C1C;'>{max_aqi:.0f}</div>
        <div class='kpi-sub'>Severe Atmospheric Spike</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class='kpi-card' style='border-top-color: #F59E0B;'>
        <div class='kpi-title'>Poor/Severe Days</div>
        <div class='kpi-value' style='color: #D97706;'>{poor_pct:.1f}%</div>
        <div class='kpi-sub'>{((filtered_df['AQI'] > 200).sum()):,} Daily Readings</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class='kpi-card' style='border-top-color: #DC2626;'>
        <div class='kpi-title'>Pollution Hotspot</div>
        <div class='kpi-value' style='color: #991B1B; font-size: 1.4rem; padding-top: 6px;'>{most_polluted}</div>
        <div class='kpi-sub'>Highest Mean AQI</div>
    </div>
    """, unsafe_allow_html=True)

with col5:
    st.markdown(f"""
    <div class='kpi-card' style='border-top-color: #10B981;'>
        <div class='kpi-title'>Cleanest City</div>
        <div class='kpi-value' style='color: #065F46; font-size: 1.4rem; padding-top: 6px;'>{cleanest}</div>
        <div class='kpi-sub'>Lowest Mean AQI</div>
    </div>
    """, unsafe_allow_html=True)

# HEALTH ALERT ADVISORY BANNER
if avg_aqi <= 50:
    adv_bg, adv_color, adv_title = "#D1FAE5", "#065F46", "🟢 CPCB Health Advisory: GOOD (Minimal Impact)"
    adv_desc = "Air quality is considered satisfactory, and air pollution poses little or no risk."
elif avg_aqi <= 100:
    adv_bg, adv_color, adv_title = "#ECFCCB", "#3F6212", "🟢 CPCB Health Advisory: SATISFACTORY (Minor Discomfort)"
    adv_desc = "Minor breathing discomfort to sensitive people, including children and asthmatic patients."
elif avg_aqi <= 200:
    adv_bg, adv_color, adv_title = "#FEF08A", "#854D0E", "🟡 CPCB Health Advisory: MODERATE (Respiratory Caution)"
    adv_desc = "Breathing discomfort to people with lung disease such as asthma, and discomfort to people with heart disease."
elif avg_aqi <= 300:
    adv_bg, adv_color, adv_title = "#FED7AA", "#9A3412", "🟠 CPCB Health Advisory: POOR (Health Alert)"
    adv_desc = "Breathing discomfort to most people on prolonged exposure. Sensitive groups should restrict outdoor physical activity."
elif avg_aqi <= 400:
    adv_bg, adv_color, adv_title = "#FECACA", "#991B1B", "🔴 CPCB Health Advisory: VERY POOR (Respiratory Illness Warning)"
    adv_desc = "Respiratory illness to the people on prolonged exposure. Significant health impacts across vulnerable demographics."
else:
    adv_bg, adv_color, adv_title = "#F3E8FF", "#581C87", "🟣 CPCB Health Advisory: SEVERE (Emergency Health Hazard)"
    adv_desc = "Healthy people may experience reduced endurance in activities; serious aggravation of heart and lung disease."

st.markdown(f"""
<div class='advisory-box' style='background-color: {adv_bg}; color: {adv_color}; border-left: 6px solid {adv_color};'>
    <strong>{adv_title}</strong>: {adv_desc}
</div>
""", unsafe_allow_html=True)

# TABS FOR INTERACTIVE VISUALIZATIONS
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Core Dashboard (Power BI View)",
    "🗺️ Geospatial Map & Hotspots",
    "🧪 Pollutants & Correlation Analysis",
    "📈 Seasonal & Historical Trends"
])

CPCB_PALETTE = {
    "Good": "#00B050",
    "Satisfactory": "#92D050",
    "Moderate": "#E6B800",
    "Poor": "#FF8C00",
    "Very Poor": "#FF3333",
    "Severe": "#7E0023"
}

with tab1:
    col_left, col_right = st.columns([3, 2])
    
    with col_left:
        st.subheader("🏙️ City-Wise AQI Comparison (Ranked)")
        if not filtered_df.empty:
            city_avg = filtered_df.groupby("City")["AQI"].mean().sort_values(ascending=True)
            
            def get_color(val):
                if val <= 50: return CPCB_PALETTE["Good"]
                elif val <= 100: return CPCB_PALETTE["Satisfactory"]
                elif val <= 200: return CPCB_PALETTE["Moderate"]
                elif val <= 300: return CPCB_PALETTE["Poor"]
                elif val <= 400: return CPCB_PALETTE["Very Poor"]
                else: return CPCB_PALETTE["Severe"]
                
            fig, ax = plt.subplots(figsize=(10, max(4, len(city_avg)*0.35)))
            bars = ax.barh(city_avg.index, city_avg.values, color=[get_color(v) for v in city_avg.values], edgecolor="#333333", linewidth=0.5)
            for b in bars:
                w = b.get_width()
                ax.text(w + 3, b.get_y() + b.get_height()/2, f"{w:.1f}", va="center", fontsize=8.5, fontweight="bold")
            ax.axvline(100, color="#92D050", linestyle="--", alpha=0.8, label="Satisfactory (100)")
            ax.axvline(200, color="#E6B800", linestyle="--", alpha=0.8, label="Moderate (200)")
            ax.set_xlabel("Mean AQI")
            ax.legend(loc="lower right")
            plt.tight_layout()
            st.pyplot(fig)
        else:
            st.info("No records match the active filters.")

    with col_right:
        st.subheader("🍩 AQI Category Distribution")
        if not filtered_df.empty:
            cat_counts = filtered_df["AQI_Category"].value_counts()
            order = ["Good", "Satisfactory", "Moderate", "Poor", "Very Poor", "Severe"]
            cat_counts = cat_counts.reindex(order).dropna()
            
            fig, ax = plt.subplots(figsize=(7, 7))
            wedges, texts, autotexts = ax.pie(
                cat_counts.values,
                labels=cat_counts.index,
                autopct="%1.1f%%",
                startangle=140,
                colors=[CPCB_PALETTE[c] for c in cat_counts.index],
                wedgeprops=dict(width=0.45, edgecolor="white", linewidth=2)
            )
            for autotext in autotexts:
                autotext.set_fontsize(9.5)
                autotext.set_fontweight("bold")
            plt.tight_layout()
            st.pyplot(fig)
        else:
            st.info("No data available.")

    st.markdown("---")
    col_bottom1, col_bottom2 = st.columns(2)
    
    with col_bottom1:
        st.subheader("📅 Monthly AQI Trend")
        if not filtered_df.empty:
            monthly = filtered_df.groupby("Month")["AQI"].mean()
            month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
            fig, ax = plt.subplots(figsize=(10, 4.5))
            ax.plot(monthly.index, monthly.values, marker="o", color="#2563EB", linewidth=2.5)
            ax.set_xticks(range(1, 13))
            ax.set_xticklabels(month_names)
            ax.set_ylabel("Mean AQI")
            ax.grid(True, linestyle=":", alpha=0.6)
            plt.tight_layout()
            st.pyplot(fig)

    with col_bottom2:
        st.subheader("📊 Pollutant Contribution Breakdown")
        if not filtered_df.empty:
            pols = ["PM2.5", "PM10", "NO2", "SO2", "CO", "O3"]
            top_c = filtered_df.groupby("City")["AQI"].mean().nlargest(min(8, filtered_df["City"].nunique())).index
            pol_df = filtered_df[filtered_df["City"].isin(top_c)].groupby("City")[pols].mean().loc[top_c]
            
            fig, ax = plt.subplots(figsize=(10, 4.5))
            bottom = np.zeros(len(pol_df))
            colors = ["#D9534F", "#F0AD4E", "#5BC0DE", "#5CB85C", "#0275D8", "#6F42C1"]
            for p, c in zip(pols, colors):
                vals = pol_df[p].fillna(0).values
                ax.bar(pol_df.index, vals, bottom=bottom, label=p, color=c, edgecolor="white", width=0.55)
                bottom += vals
            ax.set_ylabel("Concentration (µg/m³; CO mg/m³)")
            ax.tick_params(axis="x", rotation=25)
            ax.legend(loc="upper right", framealpha=0.9)
            plt.tight_layout()
            st.pyplot(fig)

with tab2:
    st.subheader("🗺️ India Air Quality Geographical Map")
    geo_df = filtered_df.groupby(["City", "State", "Latitude", "Longitude"])["AQI"].mean().reset_index()
    if not geo_df.empty:
        st.map(geo_df, latitude="Latitude", longitude="Longitude", size="AQI")
        st.dataframe(geo_df.sort_values("AQI", ascending=False), use_container_width=True)
    else:
        st.info("No geographic data available.")

with tab3:
    col_pol1, col_pol2 = st.columns(2)
    
    with col_pol1:
        st.subheader("🔥 Pollutant Correlation Heatmap")
        pols_full = ["PM2.5", "PM10", "NO", "NO2", "NOx", "NH3", "CO", "SO2", "O3", "AQI"]
        corr = filtered_df[pols_full].corr()
        
        fig, ax = plt.subplots(figsize=(8, 7))
        mask = np.triu(np.ones_like(corr, dtype=bool))
        sns.heatmap(corr, mask=mask, annot=True, fmt=".2f", cmap="coolwarm", vmin=-0.2, vmax=1.0, square=True, ax=ax)
        plt.tight_layout()
        st.pyplot(fig)
        
    with col_pol2:
        st.subheader("📉 AQI vs PM2.5 Scatter & Regression")
        clean_pm = filtered_df.dropna(subset=["AQI", "PM2.5"])
        if len(clean_pm) > 0:
            sample_pm = clean_pm.sample(n=min(2500, len(clean_pm)), random_state=42)
            fig, ax = plt.subplots(figsize=(8, 6.5))
            for cat in ["Good", "Satisfactory", "Moderate", "Poor", "Very Poor", "Severe"]:
                sub = sample_pm[sample_pm["AQI_Category"] == cat]
                ax.scatter(sub["PM2.5"], sub["AQI"], color=CPCB_PALETTE[cat], alpha=0.5, s=20, label=cat)
            
            m, b = np.polyfit(sample_pm["PM2.5"], sample_pm["AQI"], 1)
            x_vals = np.linspace(0, sample_pm["PM2.5"].max(), 100)
            ax.plot(x_vals, m * x_vals + b, color="#111111", linestyle="--", linewidth=2, label=f"y = {m:.2f}x + {b:.1f}")
            ax.set_xlabel("PM2.5 (µg/m³)")
            ax.set_ylabel("AQI")
            ax.legend(title="Category")
            ax.grid(True, linestyle=":", alpha=0.5)
            plt.tight_layout()
            st.pyplot(fig)

with tab4:
    col_seas1, col_seas2 = st.columns(2)
    
    with col_seas1:
        st.subheader("❄️ Seasonal AQI Distribution")
        season_order = ["Winter", "Post-Monsoon", "Summer", "Monsoon"]
        fig, ax = plt.subplots(figsize=(8, 5))
        sns.boxplot(x="Season", y="AQI", data=filtered_df, order=season_order, palette=["#4A90E2", "#F5A623", "#F8E71C", "#50E3C2"], showfliers=False, ax=ax)
        season_means = filtered_df.groupby("Season")["AQI"].mean().reindex(season_order)
        for i, (season, val) in enumerate(season_means.items()):
            if not np.isnan(val):
                ax.scatter(i, val, color="red", s=50, zorder=5, marker="D")
                ax.text(i, val + 8, f"{val:.1f}", ha="center", fontweight="bold", color="#990000")
        ax.set_ylabel("AQI")
        plt.tight_layout()
        st.pyplot(fig)
        
    with col_seas2:
        st.subheader("🏆 Top 5 Hotspots vs Cleanest Cities")
        city_m = filtered_df.groupby("City")["AQI"].mean()
        if len(city_m) >= 5:
            top5 = city_m.nlargest(5).reset_index()
            bot5 = city_m.nsmallest(5).sort_values(ascending=False).reset_index()
            top5["Type"] = "Hotspot"
            bot5["Type"] = "Clean"
            comp = pd.concat([top5, bot5])
            
            fig, ax = plt.subplots(figsize=(8, 5))
            colors = ["#D9534F" if t == "Hotspot" else "#5CB85C" for t in comp["Type"]]
            bars = ax.bar(comp["City"], comp["AQI"], color=colors, edgecolor="#222222", width=0.55)
            for b in bars:
                h = b.get_height()
                ax.text(b.get_x() + b.get_width()/2, h + 5, f"{h:.0f}", ha="center", fontsize=8.5, fontweight="bold")
            ax.tick_params(axis="x", rotation=30)
            ax.set_ylabel("Mean AQI")
            plt.tight_layout()
            st.pyplot(fig)

# FOOTER & EXPORT
st.markdown("---")
col_foot1, col_foot2 = st.columns([3, 1])
with col_foot1:
    st.markdown("💡 **Academic Note:** AQI is calculated using sub-indices of criteria pollutants. Statistical correlation does not indicate single-pollutant sole causality.")
with col_foot2:
    st.download_button(
        label="📥 Download Cleaned CSV",
        data=filtered_df.to_csv(index=False).encode("utf-8"),
        file_name="filtered_air_quality.csv",
        mime="text/csv"
    )

