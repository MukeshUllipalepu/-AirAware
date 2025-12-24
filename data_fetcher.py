"""
Data Fetcher Module
Handles API calls to OpenWeather for geocoding and air pollution data.
"""

import requests
from typing import Optional, Dict, Tuple


class DataFetcher:
    """Fetches air quality data from OpenWeather API."""
    
    def __init__(self, api_key: str):
        """
        Initialize DataFetcher with API key.
        
        Args:
            api_key: OpenWeather API key
        """
        self.api_key = api_key
        self.geocoding_url = "https://api.openweathermap.org/geo/1.0/direct"
        self.air_pollution_url = "https://api.openweathermap.org/data/2.5/air_pollution"
    
    def get_coordinates(self, city_name: str) -> Optional[Tuple[float, float]]:
        """
        Fetch latitude and longitude for a given city name.
        
        Args:
            city_name: Name of the city
            
        Returns:
            Tuple of (latitude, longitude) or None if city not found
        """
        try:
            params = {
                "q": city_name,
                "limit": 1,
                "appid": self.api_key
            }
            
            response = requests.get(self.geocoding_url, params=params, timeout=10)
            
            # Check for API key errors
            if response.status_code == 401:
                error_data = response.json() if response.content else {}
                error_msg = error_data.get("message", "Invalid API key")
                raise ValueError(f"Invalid API key: {error_msg}")
            
            response.raise_for_status()
            
            data = response.json()
            
            if data and len(data) > 0:
                lat = data[0]["lat"]
                lon = data[0]["lon"]
                return (lat, lon)
            else:
                return None
                
        except ValueError:
            # Re-raise API key errors
            raise
        except requests.exceptions.HTTPError as e:
            print(f"Error fetching coordinates: {e}")
            return None
        except requests.exceptions.RequestException as e:
            print(f"Error fetching coordinates: {e}")
            return None
    
    def get_air_pollution_data(self, lat: float, lon: float) -> Optional[Dict]:
        """
        Fetch air pollution data for given coordinates.
        
        Args:
            lat: Latitude
            lon: Longitude
            
        Returns:
            Dictionary containing air pollution data or None if request fails
        """
        try:
            params = {
                "lat": lat,
                "lon": lon,
                "appid": self.api_key
            }
            
            response = requests.get(self.air_pollution_url, params=params, timeout=10)
            
            # Check for API key errors
            if response.status_code == 401:
                error_data = response.json() if response.content else {}
                error_msg = error_data.get("message", "Invalid API key")
                raise ValueError(f"Invalid API key: {error_msg}")
            
            # Check for other HTTP errors
            if response.status_code == 403:
                raise ValueError("API key does not have access to Air Pollution API. Please check your subscription plan.")
            
            if response.status_code == 429:
                raise ValueError("API rate limit exceeded. Please wait a few minutes and try again.")
            
            response.raise_for_status()
            
            return response.json()
            
        except ValueError:
            # Re-raise API key errors
            raise
        except requests.exceptions.HTTPError as e:
            error_msg = f"HTTP Error {e.response.status_code}: {str(e)}"
            if e.response.status_code == 403:
                raise ValueError("API key does not have access to Air Pollution API. The free tier should include this API. Please verify your subscription.")
            raise ValueError(error_msg)
        except requests.exceptions.RequestException as e:
            raise ValueError(f"Network error: {str(e)}")
    
    def fetch_city_air_quality(self, city_name: str) -> Optional[Dict]:
        """
        Complete workflow: Get coordinates and fetch air quality data.
        
        Args:
            city_name: Name of the city
            
        Returns:
            Dictionary containing air pollution data or None if any step fails
        """
        # Step 1: Get coordinates
        coordinates = self.get_coordinates(city_name)
        
        if coordinates is None:
            return None
        
        lat, lon = coordinates
        
        # Step 2: Get air pollution data
        air_data = self.get_air_pollution_data(lat, lon)
        
        if air_data:
            # Add city name and coordinates to the response
            air_data["city"] = city_name
            air_data["coordinates"] = {"lat": lat, "lon": lon}
        
        return air_data
    
    def test_api_key(self) -> Tuple[bool, str]:
        """
        Test if the API key is valid by making a simple geocoding request.
        
        Returns:
            Tuple of (is_valid, message)
        """
        try:
            # Test with a well-known city
            params = {
                "q": "London",
                "limit": 1,
                "appid": self.api_key
            }
            
            response = requests.get(self.geocoding_url, params=params, timeout=10)
            
            if response.status_code == 401:
                error_data = response.json() if response.content else {}
                error_msg = error_data.get("message", "Invalid API key")
                return False, f"Invalid API key: {error_msg}"
            
            if response.status_code == 403:
                return False, "API key does not have access. Please check your subscription plan."
            
            if response.status_code == 429:
                return False, "API rate limit exceeded. Please wait and try again."
            
            response.raise_for_status()
            data = response.json()
            
            if data and len(data) > 0:
                return True, "API key is valid and working!"
            else:
                return False, "API key is valid but returned no data."
                
        except Exception as e:
            return False, f"Error testing API key: {str(e)}"

