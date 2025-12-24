"""
Recommendations Module
Generates health recommendations based on AQI levels and pollutant data.
"""

from typing import Dict, List, Optional


class HealthRecommendations:
    """Generates health recommendations based on air quality data."""
    
    # Detailed recommendations for each AQI level
    AQI_RECOMMENDATIONS = {
        1: {
            "title": "Good Air Quality",
            "general": [
                "✅ Air quality is satisfactory and poses little or no risk",
                "✅ Safe for all individuals to engage in outdoor activities",
                "✅ No special precautions needed"
            ],
            "sensitive": [
                "✅ Safe for sensitive groups including children, elderly, and those with respiratory conditions"
            ],
            "activities": [
                "✅ All outdoor activities are safe",
                "✅ Exercise and sports can be performed normally"
            ]
        },
        2: {
            "title": "Moderate Air Quality",
            "general": [
                "⚠️ Air quality is acceptable for most people",
                "⚠️ Some pollutants may be slightly elevated"
            ],
            "sensitive": [
                "⚠️ Sensitive individuals (children, elderly, people with heart or lung disease) should consider reducing prolonged outdoor exertion",
                "⚠️ People with asthma may experience minor symptoms"
            ],
            "activities": [
                "✅ Most people can continue normal outdoor activities",
                "⚠️ Sensitive groups should limit prolonged outdoor exercise"
            ]
        },
        3: {
            "title": "Poor Air Quality",
            "general": [
                "⚠️ Air quality is unhealthy for sensitive groups",
                "⚠️ General public may experience minor discomfort"
            ],
            "sensitive": [
                "❌ Sensitive groups should avoid prolonged outdoor activities",
                "❌ Children, elderly, and people with respiratory or heart conditions should stay indoors",
                "❌ Consider using air purifiers indoors"
            ],
            "activities": [
                "⚠️ Reduce outdoor activities, especially strenuous exercise",
                "⚠️ If you must go outside, take frequent breaks",
                "❌ Avoid outdoor sports and prolonged exposure"
            ]
        },
        4: {
            "title": "Very Poor Air Quality",
            "general": [
                "❌ Air quality is unhealthy for everyone",
                "❌ Everyone may begin to experience health effects",
                "❌ Sensitive groups may experience more serious effects"
            ],
            "sensitive": [
                "❌ Sensitive groups should avoid all outdoor activities",
                "❌ Stay indoors with windows and doors closed",
                "❌ Use air purifiers if available",
                "❌ Consider wearing N95 masks if going outside is necessary"
            ],
            "activities": [
                "❌ Avoid all outdoor activities",
                "❌ Postpone outdoor exercise and sports",
                "❌ Keep windows and doors closed",
                "❌ Use air conditioning or air purifiers"
            ]
        },
        5: {
            "title": "Severe Air Quality",
            "general": [
                "🚨 HEALTH ALERT: Air quality is hazardous",
                "🚨 Everyone may experience serious health effects",
                "🚨 Emergency conditions - take immediate precautions"
            ],
            "sensitive": [
                "🚨 Sensitive groups are at extreme risk",
                "🚨 Stay indoors at all times",
                "🚨 Use high-efficiency air purifiers",
                "🚨 If you must go outside, wear N95 or better masks",
                "🚨 Monitor for symptoms: difficulty breathing, chest pain, coughing"
            ],
            "activities": [
                "🚨 AVOID ALL OUTDOOR ACTIVITIES",
                "🚨 Stay indoors with windows and doors sealed",
                "🚨 Use air purifiers with HEPA filters",
                "🚨 Consider relocating if possible",
                "🚨 Seek medical attention if experiencing respiratory symptoms"
            ]
        }
    }
    
    @staticmethod
    def get_recommendations(aqi: Optional[int], pollutant_data: Optional[Dict] = None) -> Dict:
        """
        Generate health recommendations based on AQI level.
        
        Args:
            aqi: Air Quality Index (1-5)
            pollutant_data: Optional dictionary with pollutant concentrations
            
        Returns:
            Dictionary containing categorized recommendations
        """
        if aqi is None:
            return {
                "title": "Data Unavailable",
                "general": ["Unable to provide recommendations - air quality data not available"],
                "sensitive": [],
                "activities": []
            }
        
        # Ensure AQI is within valid range
        aqi = max(1, min(5, aqi))
        
        recommendations = HealthRecommendations.AQI_RECOMMENDATIONS.get(aqi, {
            "title": "Unknown",
            "general": ["Unable to determine air quality level"],
            "sensitive": [],
            "activities": []
        }).copy()
        
        # Add pollutant-specific recommendations if available
        if pollutant_data:
            pollutant_tips = HealthRecommendations._get_pollutant_specific_tips(pollutant_data)
            if pollutant_tips:
                recommendations["pollutant_tips"] = pollutant_tips
        
        return recommendations
    
    @staticmethod
    def _get_pollutant_specific_tips(pollutants: Dict) -> List[str]:
        """
        Generate specific tips based on elevated pollutant levels.
        
        Args:
            pollutants: Dictionary with pollutant concentrations
            
        Returns:
            List of pollutant-specific recommendations
        """
        tips = []
        
        # PM2.5 specific
        pm25 = pollutants.get("pm2_5")
        if pm25 and pm25 > 35:
            tips.append("⚠️ High PM2.5 levels detected - these fine particles can penetrate deep into lungs")
        
        # PM10 specific
        pm10 = pollutants.get("pm10")
        if pm10 and pm10 > 50:
            tips.append("⚠️ Elevated PM10 levels - reduce outdoor activities, especially near roads")
        
        # Ozone specific
        o3 = pollutants.get("o3")
        if o3 and o3 > 100:
            tips.append("⚠️ High ozone levels - avoid outdoor exercise, especially in afternoon hours")
        
        # NO2 specific
        no2 = pollutants.get("no2")
        if no2 and no2 > 200:
            tips.append("⚠️ Elevated NO2 levels - traffic-related pollution detected, avoid busy roads")
        
        # CO specific
        co = pollutants.get("co")
        if co and co > 10000:  # 10 mg/m³ in μg/m³
            tips.append("⚠️ High carbon monoxide levels - ensure proper ventilation if using gas appliances")
        
        # SO2 specific
        so2 = pollutants.get("so2")
        if so2 and so2 > 20:
            tips.append("⚠️ Elevated SO2 levels - industrial pollution may be present")
        
        return tips
    
    @staticmethod
    def get_quick_tip(aqi: Optional[int]) -> str:
        """
        Get a quick one-line health tip based on AQI.
        
        Args:
            aqi: Air Quality Index
            
        Returns:
            Quick tip string
        """
        if aqi is None:
            return "Check air quality data availability"
        
        quick_tips = {
            1: "✅ Great air quality - enjoy outdoor activities!",
            2: "⚠️ Air quality is acceptable - sensitive groups should take care",
            3: "⚠️ Reduce outdoor activity - air quality is poor",
            4: "❌ Avoid outdoor exposure - air quality is very poor",
            5: "🚨 Stay indoors - air quality is severe!"
        }
        
        return quick_tips.get(aqi, "Check air quality status")

