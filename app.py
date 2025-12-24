"""
AirAware - Real-time Air Quality Monitoring Dashboard
Main Streamlit application file.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
import os
import requests
from typing import Dict
from dotenv import load_dotenv

# Import custom modules
from data_fetcher import DataFetcher
from data_processing import DataProcessor
from analysis import AirQualityAnalyzer
from recommendations import HealthRecommendations

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="AirAware - Air Quality Monitor",
    page_icon="🌬️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .aqi-badge {
        font-size: 2.5rem;
        font-weight: bold;
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        margin: 1rem 0;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 8px;
        margin: 0.5rem 0;
    }
    </style>
""", unsafe_allow_html=True)


def initialize_session_state():
    """Initialize session state variables."""
    if "api_key" not in st.session_state:
        # Get API key from environment, strip whitespace
        api_key = os.getenv("OPENWEATHER_API_KEY", "").strip()
        st.session_state.api_key = api_key
    if "historical_data" not in st.session_state:
        st.session_state.historical_data = []


def get_api_key():
    """Get API key from user input or environment variable."""
    api_key = st.session_state.get("api_key", "").strip()
    
    if not api_key:
        st.sidebar.warning("⚠️ API Key Required")
        api_key_input = st.sidebar.text_input(
            "Enter OpenWeather API Key:",
            type="password",
            help="Get your free API key from https://openweathermap.org/api"
        )
        if api_key_input:
            # Strip whitespace from user input
            api_key = api_key_input.strip()
            st.session_state.api_key = api_key
            st.rerun()
    
    return api_key


def display_aqi_badge(aqi: int, category: Dict):
    """Display AQI badge with color coding."""
    color = category["color"]
    name = category["name"]
    
    st.markdown(
        f"""
        <div class="aqi-badge" style="background-color: {color}; color: white;">
            AQI: {aqi} - {name}
        </div>
        """,
        unsafe_allow_html=True
    )


def main():
    """Main application function."""
    initialize_session_state()
    
    # Header
    st.markdown('<h1 class="main-header">🌬️ AirAware</h1>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; font-size: 1.2rem; color: #666;">Real-time Air Quality Monitoring Dashboard</p>', unsafe_allow_html=True)
    
    # Sidebar
    st.sidebar.title("⚙️ Settings")
    
    # Get API key
    api_key = get_api_key()
    
    if not api_key:
        st.error("❌ Please enter your OpenWeather API key in the sidebar to continue.")
        st.info("💡 Get your free API key from: https://openweathermap.org/api")
        return
    
    # Debug: Show API key status and test button
    if api_key:
        with st.sidebar.expander("🔑 API Key Status", expanded=False):
            st.caption(f"Key loaded: {api_key[:8]}...{api_key[-4:] if len(api_key) > 12 else '****'}")
            st.caption(f"Length: {len(api_key)} characters")
            
            # Test API key button
            if st.button("🧪 Test API Key", use_container_width=True):
                with st.spinner("Testing API key..."):
                    fetcher = DataFetcher(api_key)
                    is_valid, message = fetcher.test_api_key()
                    if is_valid:
                        st.success(f"✅ {message}")
                    else:
                        st.error(f"❌ {message}")
                        if "does not have access" in message.lower():
                            st.info("💡 **Note:** The Air Pollution API is included in the free tier. If you're getting this error:\n- Wait 10-60 minutes after creating the key\n- Make sure you're using the correct key\n- Check your OpenWeather dashboard for API access status")
    
    # City input
    st.sidebar.markdown("---")
    st.sidebar.subheader("📍 City Selection")
    city_name = st.sidebar.text_input(
        "Enter city name:",
        value="London",
        placeholder="e.g., London, New York, Tokyo"
    )
    
    # Fetch button
    if st.sidebar.button("🔍 Fetch Air Quality", type="primary"):
        if city_name:
            with st.spinner(f"Fetching air quality data for {city_name}..."):
                try:
                    # Initialize fetcher
                    fetcher = DataFetcher(api_key)
                    
                    # Fetch data
                    with st.spinner(f"Fetching air quality data for {city_name}..."):
                        raw_data = fetcher.fetch_city_air_quality(city_name)
                    
                    if raw_data:
                        # Process data
                        processor = DataProcessor()
                        processed_data = processor.extract_air_quality_data(raw_data)
                        
                        if processed_data:
                            # Store in session state
                            st.session_state.current_data = processed_data
                            st.session_state.current_city = city_name
                            
                            # Add to historical data (for trend analysis)
                            if "historical_data" not in st.session_state:
                                st.session_state.historical_data = []
                            
                            # Limit historical data to last 10 entries
                            st.session_state.historical_data.append(processed_data)
                            if len(st.session_state.historical_data) > 10:
                                st.session_state.historical_data = st.session_state.historical_data[-10:]
                            
                            st.success(f"✅ Air quality data fetched for {city_name}!")
                        else:
                            st.error("❌ Failed to process air quality data.")
                    else:
                        st.error(f"❌ Could not fetch air quality data for {city_name}.")
                        st.info("💡 **Possible issues:**\n- City name not found\n- API key invalid\n- Network connection problem\n- API service temporarily unavailable")
                        
                except ValueError as e:
                    # Handle API key errors specifically
                    error_msg = str(e)
                    if "Invalid API key" in error_msg:
                        st.error("❌ **Invalid API Key Error**")
                        st.error("Your OpenWeather API key is invalid or expired.")
                        st.info("""
                        **How to fix:**
                        1. Verify your API key is "Active" in OpenWeather dashboard
                        2. **Wait 10-60 minutes** if you just created the key (activation delay)
                        3. Make sure you copied the entire key (32 characters, no spaces)
                        4. Try the "🧪 Test API Key" button in the sidebar to verify
                        5. If still not working, try generating a new API key
                        """)
                        # Don't clear the key - let user test it first
                    elif "does not have access" in error_msg.lower():
                        st.error("❌ **API Access Error**")
                        st.error("Your API key doesn't have access to the Air Pollution API.")
                        st.info("""
                        **Important Notes:**
                        - The Air Pollution API is included in the **free tier**
                        - If your key shows "Active" but still gets this error:
                          1. Wait 10-60 minutes for the key to fully activate
                          2. Make sure you're using the correct API key
                          3. Check if there are any restrictions on your account
                          4. Try generating a new API key
                        """)
                    else:
                        st.error(f"❌ {error_msg}")
                except requests.exceptions.RequestException as e:
                    st.error(f"❌ Network error: {str(e)}")
                    st.info("💡 Please check your internet connection and try again.")
                except Exception as e:
                    st.error(f"❌ An error occurred: {str(e)}")
                    st.exception(e)  # Show full traceback for debugging
        else:
            st.warning("⚠️ Please enter a city name.")
    
    # Display data if available
    if "current_data" in st.session_state:
        processed_data = st.session_state.current_data
        city = st.session_state.get("current_city", "Unknown")
        
        # Analyze AQI
        analyzer = AirQualityAnalyzer()
        aqi = processed_data.get("aqi")
        category = analyzer.categorize_aqi(aqi)
        
        # Main content area
        st.markdown("---")
        
        # AQI Display Section
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col2:
            st.subheader(f"📍 {city}")
            display_aqi_badge(aqi, category)
            st.markdown(f"<p style='text-align: center;'>{category['description']}</p>", unsafe_allow_html=True)
        
        # Pollutant Levels Section
        st.markdown("---")
        st.subheader("📊 Pollutant Levels")
        
        pollutants = processed_data.get("pollutants", {})
        
        # Create columns for pollutants
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("PM2.5", f"{pollutants.get('pm2_5', 0):.2f} μg/m³")
            st.metric("PM10", f"{pollutants.get('pm10', 0):.2f} μg/m³")
        
        with col2:
            st.metric("CO", f"{pollutants.get('co', 0):.2f} μg/m³")
            st.metric("NO₂", f"{pollutants.get('no2', 0):.2f} μg/m³")
        
        with col3:
            st.metric("SO₂", f"{pollutants.get('so2', 0):.2f} μg/m³")
            st.metric("O₃", f"{pollutants.get('o3', 0):.2f} μg/m³")
        
        # AQI Trend Chart (if historical data available)
        if len(st.session_state.historical_data) > 1:
            st.markdown("---")
            st.subheader("📈 AQI Trend")
            
            # Prepare trend data
            trend_data = []
            for data_point in st.session_state.historical_data:
                trend_data.append({
                    "Timestamp": datetime.fromtimestamp(data_point.get("timestamp", 0)),
                    "AQI": data_point.get("aqi")
                })
            
            trend_df = pd.DataFrame(trend_data)
            trend_df = trend_df.sort_values("Timestamp")
            
            # Create line chart
            fig = px.line(
                trend_df,
                x="Timestamp",
                y="AQI",
                title="Air Quality Index Trend",
                markers=True,
                labels={"AQI": "Air Quality Index", "Timestamp": "Time"}
            )
            
            # Add color coding based on AQI levels
            fig.update_traces(
                line=dict(color="#1f77b4", width=3),
                marker=dict(size=10)
            )
            
            # Add horizontal reference lines for AQI levels
            fig.add_hline(y=1, line_dash="dash", line_color="green", annotation_text="Good")
            fig.add_hline(y=2, line_dash="dash", line_color="yellow", annotation_text="Moderate")
            fig.add_hline(y=3, line_dash="dash", line_color="orange", annotation_text="Poor")
            fig.add_hline(y=4, line_dash="dash", line_color="red", annotation_text="Very Poor")
            fig.add_hline(y=5, line_dash="dash", line_color="purple", annotation_text="Severe")
            
            fig.update_layout(
                height=400,
                xaxis_title="Time",
                yaxis_title="AQI Level",
                yaxis=dict(range=[0.5, 5.5], tickmode="linear", tick0=1, dtick=1)
            )
            
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("💡 Fetch air quality data multiple times to see the trend chart.")
        
        # Health Recommendations Section
        st.markdown("---")
        st.subheader("💡 Health Recommendations")
        
        # Get recommendations
        recommender = HealthRecommendations()
        recommendations = recommender.get_recommendations(aqi, pollutants)
        
        # Display quick tip
        quick_tip = recommender.get_quick_tip(aqi)
        st.info(quick_tip)
        
        # Display detailed recommendations
        st.markdown(f"### {recommendations['title']}")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 👥 General Public")
            for tip in recommendations.get("general", []):
                st.markdown(f"- {tip}")
            
            st.markdown("#### 🏃 Activities")
            for tip in recommendations.get("activities", []):
                st.markdown(f"- {tip}")
        
        with col2:
            st.markdown("#### 👶 Sensitive Groups")
            for tip in recommendations.get("sensitive", []):
                st.markdown(f"- {tip}")
            
            # Pollutant-specific tips
            if "pollutant_tips" in recommendations:
                st.markdown("#### ⚠️ Pollutant-Specific Tips")
                for tip in recommendations["pollutant_tips"]:
                    st.markdown(f"- {tip}")
        
        # Data Table
        st.markdown("---")
        st.subheader("📋 Detailed Data")
        
        processor = DataProcessor()
        df = processor.create_dataframe(processed_data)
        st.dataframe(df, use_container_width=True, hide_index=True)
        
        # Coordinates info
        coords = processed_data.get("coordinates", {})
        if coords:
            st.caption(f"📍 Coordinates: {coords.get('lat', 'N/A')}, {coords.get('lon', 'N/A')}")
    
    else:
        # Welcome message
        st.info("👈 Enter a city name in the sidebar and click 'Fetch Air Quality' to get started!")
        
        # Example cities
        st.markdown("### 🌍 Popular Cities")
        example_cities = ["London", "New York", "Tokyo", "Paris", "Delhi", "Beijing", "Mumbai", "Los Angeles"]
        
        cols = st.columns(4)
        for idx, city in enumerate(example_cities):
            with cols[idx % 4]:
                if st.button(f"📍 {city}", key=f"city_{idx}"):
                    st.session_state.city_input = city
                    st.rerun()


if __name__ == "__main__":
    main()

