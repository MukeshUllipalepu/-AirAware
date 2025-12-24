"""
Data Processing Module
Cleans and structures API response data using Pandas.
"""

import pandas as pd
from typing import Dict, Optional


class DataProcessor:
    """Processes and structures air quality data."""
    
    @staticmethod
    def extract_air_quality_data(raw_data: Dict) -> Optional[Dict]:
        """
        Extract and structure air quality data from API response.
        
        Args:
            raw_data: Raw API response dictionary
            
        Returns:
            Structured dictionary with air quality metrics or None if invalid
        """
        if not raw_data or "list" not in raw_data or len(raw_data["list"]) == 0:
            return None
        
        # Extract the first (most recent) data point
        data_point = raw_data["list"][0]
        
        # Extract main AQI
        aqi = data_point.get("main", {}).get("aqi", None)
        
        # Extract components (pollutants)
        components = data_point.get("components", {})
        
        # Extract timestamp
        timestamp = data_point.get("dt", None)
        
        # Structure the data
        processed_data = {
            "aqi": aqi,
            "timestamp": timestamp,
            "pollutants": {
                "pm2_5": components.get("pm2_5", None),  # μg/m³
                "pm10": components.get("pm10", None),      # μg/m³
                "co": components.get("co", None),          # μg/m³
                "no2": components.get("no2", None),       # μg/m³
                "so2": components.get("so2", None),        # μg/m³
                "o3": components.get("o3", None)          # μg/m³
            },
            "city": raw_data.get("city", "Unknown"),
            "coordinates": raw_data.get("coordinates", {})
        }
        
        return processed_data
    
    @staticmethod
    def create_dataframe(processed_data: Dict) -> pd.DataFrame:
        """
        Convert processed data to Pandas DataFrame for easier manipulation.
        
        Args:
            processed_data: Structured air quality data dictionary
            
        Returns:
            Pandas DataFrame with air quality metrics
        """
        if not processed_data:
            return pd.DataFrame()
        
        # Create a single-row DataFrame
        data = {
            "City": [processed_data.get("city", "Unknown")],
            "AQI": [processed_data.get("aqi", None)],
            "PM2.5 (μg/m³)": [processed_data["pollutants"].get("pm2_5", None)],
            "PM10 (μg/m³)": [processed_data["pollutants"].get("pm10", None)],
            "CO (μg/m³)": [processed_data["pollutants"].get("co", None)],
            "NO2 (μg/m³)": [processed_data["pollutants"].get("no2", None)],
            "SO2 (μg/m³)": [processed_data["pollutants"].get("so2", None)],
            "O3 (μg/m³)": [processed_data["pollutants"].get("o3", None)],
            "Timestamp": [processed_data.get("timestamp", None)]
        }
        
        df = pd.DataFrame(data)
        
        # Convert timestamp to datetime if available
        if df["Timestamp"].notna().any():
            df["Timestamp"] = pd.to_datetime(df["Timestamp"], unit="s")
        
        return df
    
    @staticmethod
    def format_pollutant_value(value: Optional[float], unit: str = "μg/m³") -> str:
        """
        Format pollutant value for display.
        
        Args:
            value: Pollutant concentration value
            unit: Unit of measurement
            
        Returns:
            Formatted string
        """
        if value is None:
            return "N/A"
        return f"{value:.2f} {unit}"

