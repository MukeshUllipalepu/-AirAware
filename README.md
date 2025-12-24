# 🌬️ AirAware - Real-time Air Quality Monitoring Dashboard

AirAware is a comprehensive Python + Streamlit application that provides real-time air quality monitoring, analysis, and health recommendations based on air pollution data from the OpenWeather API.

## ✨ Features

- **Real-time Air Quality Data**: Fetch current air quality data for any city worldwide
- **AQI Categorization**: Color-coded Air Quality Index (1-5) with clear health status
- **Pollutant Analysis**: Detailed breakdown of PM2.5, PM10, CO, NO₂, SO₂, and O₃ levels
- **Trend Visualization**: Interactive line charts showing AQI trends over time
- **Health Recommendations**: Personalized health advice based on air quality levels
- **Clean UI**: Modern, user-friendly interface with intuitive navigation

## 🛠️ Tech Stack

- **Python 3.12.3**
- **Streamlit** - Web application framework
- **Pandas** - Data processing and manipulation
- **Requests** - HTTP library for API calls
- **Plotly** - Interactive data visualization
- **python-dotenv** - Environment variable management

## 📋 Prerequisites

1. Python 3.12.3 or higher
2. OpenWeather API key (free at [openweathermap.org](https://openweathermap.org/api))

## 🚀 Installation

1. **Clone or download the project**
   ```bash
   cd AirAware
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up API key**
   
   Option 1: Create a `.env` file in the project root:
   ```
   OPENWEATHER_API_KEY=your_api_key_here
   ```
   
   Option 2: Enter the API key directly in the Streamlit sidebar when running the app

## 🎯 Usage

1. **Run the Streamlit app**
   ```bash
   streamlit run app.py
   ```

2. **Enter your API key** (if not in `.env` file)
   - The app will prompt you in the sidebar

3. **Enter a city name** in the sidebar input field

4. **Click "Fetch Air Quality"** to get real-time data

5. **View the dashboard** with:
   - Current AQI level and status
   - Pollutant concentrations
   - AQI trend chart (after multiple fetches)
   - Health recommendations
   - Detailed data table

## 📁 Project Structure

```
AirAware/
├── app.py                 # Main Streamlit application
├── data_fetcher.py        # API calls (geocoding & air pollution)
├── data_processing.py      # Data cleaning and structuring
├── analysis.py            # AQI categorization and trends
├── recommendations.py     # Health advice logic
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
└── .env                  # Environment variables (create this)
```

## 🔍 AQI Levels

| AQI | Level | Description | Health Impact |
|-----|-------|-------------|---------------|
| 1 | Good | Air quality is satisfactory | Safe for all |
| 2 | Moderate | Acceptable for most people | Sensitive people take care |
| 3 | Poor | Sensitive groups may experience effects | Reduce outdoor activity |
| 4 | Very Poor | Everyone may begin to experience effects | Avoid outdoor exposure |
| 5 | Severe | Health alert: serious effects | Stay indoors, wear masks |

## 📊 API Information

### OpenWeather Air Pollution API
- **Base URL**: `https://api.openweathermap.org/data/2.5/air_pollution`
- **Geocoding API**: `https://api.openweathermap.org/geo/1.0/direct`
- **Free Tier**: 1,000 calls/day, 60 calls/minute

### Pollutant Units
- PM2.5, PM10, CO, NO₂, SO₂, O₃: μg/m³ (micrograms per cubic meter)

## 🎨 Features in Detail

### 1. City Selection
- Enter any city name worldwide
- Automatic geocoding to fetch coordinates
- Support for multiple city name formats

### 2. AQI Display
- Color-coded badges for quick status recognition
- Clear categorization with descriptions
- Visual indicators for health risk levels

### 3. Pollutant Breakdown
- Real-time concentrations for 6 major pollutants
- Comparison with WHO guidelines
- Easy-to-read metric cards

### 4. Trend Analysis
- Historical AQI tracking (last 10 fetches)
- Interactive Plotly charts
- Reference lines for AQI thresholds

### 5. Health Recommendations
- General public advice
- Sensitive group guidelines
- Activity recommendations
- Pollutant-specific tips

## 🔧 Configuration

### Environment Variables
Create a `.env` file with:
```
OPENWEATHER_API_KEY=your_api_key_here
```

### Customization
- Modify AQI thresholds in `analysis.py`
- Adjust recommendations in `recommendations.py`
- Customize UI styling in `app.py`

## 🐛 Troubleshooting

### API Key Issues

**Error: "Invalid API key" (401 Unauthorized)**

This means your API key is invalid, expired, or not properly configured. Here's how to fix it:

1. **Get a Free API Key:**
   - Visit: https://openweathermap.org/api
   - Sign up for a free account (no credit card required)
   - Go to your account dashboard → API keys
   - Copy your API key (it may take a few minutes to activate)

2. **Set Your API Key:**
   
   **Option A: Using .env file (Recommended)**
   - Create a `.env` file in the project root
   - Add: `OPENWEATHER_API_KEY=your_actual_api_key_here`
   - Make sure there are no spaces or quotes around the key
   
   **Option B: Using Streamlit Sidebar**
   - Enter the API key directly in the sidebar when the app runs
   - The key will be saved in your session

3. **Verify Your API Key:**
   - Make sure you copied the entire key (usually 32 characters)
   - Check that there are no extra spaces
   - Wait a few minutes if you just created the key (activation delay)

4. **Check API Key Status:**
   - Log into your OpenWeather account
   - Check if the key is active
   - Verify you haven't exceeded the free tier limits (1,000 calls/day)

### City Not Found
- Try using official city names
- Include country name for clarity (e.g., "London, UK")
- Check spelling and formatting

### No Data Displayed
- Verify internet connection
- Check API service status
- Review error messages in the app
- Ensure your API key has access to the Air Pollution API (free tier includes it)

## 📝 Code Quality

- **Modular Architecture**: Separated concerns across multiple files
- **Well-Commented**: Beginner-friendly code with clear explanations
- **Error Handling**: Graceful error handling and user feedback
- **Type Hints**: Type annotations for better code clarity
- **Best Practices**: Follows Python and Streamlit conventions

## 🤝 Contributing

This is an interview-ready project demonstrating:
- API integration
- Data processing with Pandas
- Interactive visualizations
- Clean code architecture
- User-friendly UI design

## 📄 License

This project is open source and available for educational purposes.

## 🙏 Acknowledgments

- OpenWeather for providing the air quality API
- Streamlit for the excellent framework
- Plotly for interactive visualizations

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Review API documentation
3. Verify all dependencies are installed

---

**Built with ❤️ for clean air awareness**

