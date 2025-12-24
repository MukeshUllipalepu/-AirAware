"""
Analysis Module
Categorizes AQI levels and analyzes trends.
"""

from typing import Dict, List, Optional
import pandas as pd


class AirQualityAnalyzer:
    """Analyzes air quality data and categorizes AQI levels."""
    
    # AQI level definitions
    AQI_LEVELS = {
        1: {"name": "Good", "color": "#00E400", "description": "Air quality is satisfactory"},
        2: {"name": "Moderate", "color": "#FFFF00", "description": "Acceptable for most people"},
        3: {"name": "Poor", "color": "#FF7E00", "description": "Sensitive groups may experience effects"},
        4: {"name": "Very Poor", "color": "#FF0000", "description": "Everyone may begin to experience effects"},
        5: {"name": "Severe", "color": "#8F3F97", "description": "Health alert: everyone may experience serious effects"}
    }
    
    @staticmethod
    def categorize_aqi(aqi: Optional[int]) -> Dict:
        """
        Categorize AQI value into health level.
        
        Args:
            aqi: Air Quality Index (1-5)
            
        Returns:
            Dictionary with AQI category information
        """
        if aqi is None:
            return {
                "level": None,
                "name": "Unknown",
                "color": "#808080",
                "description": "Data not available"
            }
        
        # Ensure AQI is within valid range (1-5)
        aqi = max(1, min(5, aqi))
        
        return AirQualityAnalyzer.AQI_LEVELS.get(aqi, {
            "level": aqi,
            "name": "Unknown",
            "color": "#808080",
            "description": "Invalid AQI value"
        })
    
    @staticmethod
    def get_aqi_trend(historical_data: List[Dict]) -> pd.DataFrame:
        """
        Prepare data for AQI trend visualization.
        
        Args:
            historical_data: List of air quality data points over time
            
        Returns:
            DataFrame with timestamp and AQI values for plotting
        """
        if not historical_data:
            return pd.DataFrame()
        
        trend_data = []
        for data_point in historical_data:
            aqi = data_point.get("aqi")
            timestamp = data_point.get("timestamp")
            
            if aqi is not None and timestamp is not None:
                trend_data.append({
                    "Timestamp": pd.to_datetime(timestamp, unit="s"),
                    "AQI": aqi
                })
        
        if trend_data:
            df = pd.DataFrame(trend_data)
            df = df.sort_values("Timestamp")
            return df
        
        return pd.DataFrame()
    
    @staticmethod
    def get_pollutant_summary(processed_data: Dict) -> Dict[str, Dict]:
        """
        Get summary statistics for each pollutant.
        
        Args:
            processed_data: Structured air quality data
            
        Returns:
            Dictionary with pollutant summaries
        """
        if not processed_data or "pollutants" not in processed_data:
            return {}
        
        pollutants = processed_data["pollutants"]
        
        # WHO Air Quality Guidelines (for reference)
        who_guidelines = {
            "pm2_5": 15,  # Annual mean
            "pm10": 45,   # Annual mean
            "co": 10,     # 8-hour mean (mg/m³, but API returns μg/m³)
            "no2": 25,    # Annual mean
            "so2": 40,    # 24-hour mean
            "o3": 100     # 8-hour mean
        }
        
        summary = {}
        
        for pollutant_key, value in pollutants.items():
            if value is not None:
                guideline = who_guidelines.get(pollutant_key, None)
                status = "Within limits"
                
                if guideline:
                    # For CO, convert from μg/m³ to mg/m³ for comparison
                    if pollutant_key == "co":
                        value_mg = value / 1000
                        if value_mg > guideline:
                            status = "Exceeds WHO guideline"
                    elif value > guideline:
                        status = "Exceeds WHO guideline"
                
                summary[pollutant_key] = {
                    "value": value,
                    "status": status,
                    "guideline": guideline
                }
        
        return summary

