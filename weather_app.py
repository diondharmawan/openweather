"""
Weather Application dengan NiceGUI Framework
=============================================
Aplikasi web cuaca modern dengan fitur:
- OOP (Object-Oriented Programming)
- Integrasi API Open-Meteo (gratis)
- Geocoding untuk pencarian kota
- Dashboard interaktif dengan forecast
- Grafik suhu dan data lengkap

Author: Weather App Team
License: MIT
"""

import httpx
from datetime import datetime, timedelta
from typing import Optional, List, Dict
from dataclasses import dataclass
from nicegui import ui, app
from geopy.geocoders import Nominatim
import asyncio


# ============================================================================
# CLASS 1: WeatherData - Struktur Data Cuaca (OOP)
# ============================================================================
@dataclass
class WeatherData:
    """
    Class untuk menyimpan data cuaca.
    Menggunakan dataclass untuk struktur data yang bersih dan maintainable.
    """
    city_name: str
    latitude: float
    longitude: float
    current_temp: float
    current_humidity: int
    current_wind_speed: float
    weather_condition: str
    sunrise_time: str
    sunset_time: str
    forecast_days: List[Dict]  # List untuk menyimpan data forecast (LIST requirement)
    
    def format_temperature(self) -> str:
        """String manipulation: Format suhu dengan simbol derajat"""
        return f"{self.current_temp:.1f}°C"
    
    def format_wind_speed(self) -> str:
        """String manipulation: Format kecepatan angin"""
        return f"{self.current_wind_speed:.1f} km/h"
    
    def get_weather_emoji(self) -> str:
        """
        Branching (IF-ELSE): Menentukan emoji berdasarkan kondisi cuaca
        Demonstrasi percabangan untuk requirement
        """
        condition = self.weather_condition.lower()
        
        # Percabangan untuk menentukan emoji (IF-ELSE requirement)
        if "rain" in condition or "drizzle" in condition:
            return "🌧️"
        elif "cloud" in condition:
            return "☁️"
        elif "clear" in condition or "sunny" in condition:
            return "☀️"
        elif "snow" in condition:
            return "❄️"
        elif "thunder" in condition or "storm" in condition:
            return "⛈️"
        else:
            return "🌤️"


# ============================================================================
# CLASS 2: WeatherApp - Logika Aplikasi Utama (OOP)
# ============================================================================
class WeatherApp:
    """
    Class utama untuk mengelola aplikasi cuaca.
    Menampung logika backend (API calls) dan frontend (UI rendering).
    Client-Server architecture dengan pemisahan concern yang jelas.
    """
    
    def __init__(self):
        """Constructor untuk inisialisasi aplikasi"""
        self.geolocator = Nominatim(user_agent="weather_app_nicegui")
        self.current_weather: Optional[WeatherData] = None
        self.loading = False
        self.content_container = None
        
    # ========================================================================
    # FUNCTION 1: Geocoding - Konversi nama kota ke koordinat
    # ========================================================================
    async def geocode_city(self, city_name: str) -> Optional[tuple]:
        """
        Function untuk geocoding: konversi nama kota menjadi koordinat.
        Returns: (latitude, longitude, full_location_name) atau None jika gagal
        
        Demonstrasi:
        - Function definition (FUNCTION requirement)
        - Error handling dengan try-except (BRANCHING requirement)
        - String manipulation untuk processing nama kota
        """
        try:
            # String manipulation: Clean dan format input kota
            city_clean = city_name.strip().title()
            
            # Async geocoding menggunakan asyncio
            loop = asyncio.get_event_loop()
            location = await loop.run_in_executor(
                None, 
                self.geolocator.geocode, 
                city_clean
            )
            
            # Branching: Cek apakah lokasi ditemukan (IF-ELSE)
            if location:
                return (location.latitude, location.longitude, location.address)
            else:
                return None
                
        except Exception as e:
            # Error handling (BRANCHING requirement)
            print(f"Geocoding error: {e}")
            return None
    
    # ========================================================================
    # FUNCTION 2: Fetch Weather Data - Ambil data dari Open-Meteo API
    # ========================================================================
    async def fetch_weather_data(self, latitude: float, longitude: float, city_name: str) -> Optional[WeatherData]:
        """
        Function untuk mengambil data cuaca dari Open-Meteo API.
        Backend service untuk mendapatkan data weather dari external API.
        
        Demonstrasi:
        - Async function untuk non-blocking API call
        - Error handling (BRANCHING - try/except)
        - List processing untuk forecast data (LIST requirement)
        - String manipulation untuk formatting waktu
        """
        try:
            # URL Open-Meteo API dengan parameter lengkap
            url = "https://api.open-meteo.com/v1/forecast"
            params = {
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
                "daily": "temperature_2m_max,temperature_2m_min,sunrise,sunset,weathercode",
                "timezone": "Asia/Jakarta",
                "forecast_days": 5
            }
            
            # Async HTTP request menggunakan httpx
            async with httpx.AsyncClient(timeout=10.0) as client:
                response = await client.get(url, params=params)
                response.raise_for_status()
                data = response.json()
            
            # Process current weather
            current = data.get("current", {})
            daily = data.get("daily", {})
            
            # Determine weather condition berdasarkan weathercode (BRANCHING)
            weather_code = daily.get("weathercode", [0])[0] if daily.get("weathercode") else 0
            weather_condition = self._interpret_weather_code(weather_code)
            
            # String manipulation: Format sunrise/sunset time
            sunrise_raw = daily.get("sunrise", [""])[0]
            sunset_raw = daily.get("sunset", [""])[0]
            sunrise_time = self._format_time(sunrise_raw)
            sunset_time = self._format_time(sunset_raw)
            
            # LIST: Create forecast list dengan looping (LIST + LOOPING requirement)
            forecast_days = []
            dates = daily.get("time", [])
            temp_max = daily.get("temperature_2m_max", [])
            temp_min = daily.get("temperature_2m_min", [])
            weather_codes = daily.get("weathercode", [])
            
            # LOOPING: Iterasi untuk membuat list forecast (LOOPING requirement)
            for i in range(len(dates)):
                # String manipulation: format tanggal
                date_str = self._format_date(dates[i])
                
                forecast_days.append({
                    "date": date_str,
                    "temp_max": temp_max[i] if i < len(temp_max) else 0,
                    "temp_min": temp_min[i] if i < len(temp_min) else 0,
                    "weather_code": weather_codes[i] if i < len(weather_codes) else 0,
                    "condition": self._interpret_weather_code(weather_codes[i]) if i < len(weather_codes) else "Unknown"
                })
            
            # Create WeatherData object
            weather_data = WeatherData(
                city_name=city_name,
                latitude=latitude,
                longitude=longitude,
                current_temp=current.get("temperature_2m", 0),
                current_humidity=current.get("relative_humidity_2m", 0),
                current_wind_speed=current.get("wind_speed_10m", 0),
                weather_condition=weather_condition,
                sunrise_time=sunrise_time,
                sunset_time=sunset_time,
                forecast_days=forecast_days
            )
            
            return weather_data
            
        except httpx.TimeoutException:
            # Error handling - timeout (BRANCHING)
            ui.notify("Request timeout. Please try again.", type="negative")
            return None
        except httpx.HTTPError as e:
            # Error handling - HTTP error (BRANCHING)
            ui.notify(f"HTTP Error: {e}", type="negative")
            return None
        except Exception as e:
            # Error handling - general error (BRANCHING)
            ui.notify(f"Error fetching weather: {e}", type="negative")
            return None
    
    # ========================================================================
    # FUNCTION 3: Helper Functions - String Manipulation & Processing
    # ========================================================================
    def _format_time(self, time_str: str) -> str:
        """String manipulation: Format ISO time ke readable format"""
        try:
            if not time_str:
                return "N/A"
            dt = datetime.fromisoformat(time_str)
            return dt.strftime("%H:%M")
        except:
            return "N/A"
    
    def _format_date(self, date_str: str) -> str:
        """String manipulation: Format date ke readable format"""
        try:
            dt = datetime.fromisoformat(date_str)
            return dt.strftime("%a, %d %b")
        except:
            return date_str
    
    def _interpret_weather_code(self, code: int) -> str:
        """
        BRANCHING: Interpretasi weather code ke kondisi cuaca
        Weather code dari Open-Meteo API
        """
        # Multiple IF-ELIF-ELSE untuk interpretasi code (BRANCHING requirement)
        if code == 0:
            return "Clear Sky"
        elif code in [1, 2, 3]:
            return "Partly Cloudy"
        elif code in [45, 48]:
            return "Foggy"
        elif code in [51, 53, 55]:
            return "Drizzle"
        elif code in [61, 63, 65]:
            return "Rain"
        elif code in [71, 73, 75]:
            return "Snow"
        elif code in [80, 81, 82]:
            return "Rain Showers"
        elif code in [95, 96, 99]:
            return "Thunderstorm"
        else:
            return "Unknown"
    
    def _get_forecast_emoji(self, weather_code: int) -> str:
        """BRANCHING: Get emoji berdasarkan weather code"""
        condition = self._interpret_weather_code(weather_code).lower()
        
        if "rain" in condition or "drizzle" in condition:
            return "🌧️"
        elif "cloud" in condition:
            return "☁️"
        elif "clear" in condition:
            return "☀️"
        elif "snow" in condition:
            return "❄️"
        elif "thunder" in condition or "storm" in condition:
            return "⛈️"
        else:
            return "🌤️"
    
    # ========================================================================
    # FUNCTION 4: Search Handler - Handle pencarian kota
    # ========================================================================
    async def handle_search(self, city_name: str):
        """
        Function untuk handle pencarian kota.
        Client-side handler yang memanggil backend services.
        """
        # Branching: Validasi input (IF-ELSE)
        if not city_name or len(city_name.strip()) < 2:
            ui.notify("Please enter a valid city name", type="warning")
            return
        
        self.loading = True
        ui.notify(f"Searching weather for {city_name}...", type="info")
        
        # Call geocoding service (FUNCTION call)
        geo_result = await self.geocode_city(city_name)
        
        # Branching: Cek hasil geocoding (IF-ELSE)
        if not geo_result:
            ui.notify(f"City '{city_name}' not found", type="negative")
            self.loading = False
            return
        
        lat, lon, full_name = geo_result
        
        # Call weather service (FUNCTION call)
        weather_data = await self.fetch_weather_data(lat, lon, city_name)
        
        # Branching: Cek hasil weather fetch (IF-ELSE)
        if weather_data:
            self.current_weather = weather_data
            ui.notify(f"Weather data loaded for {city_name}!", type="positive")
            # Refresh UI using refreshable pattern
            if self.content_container:
                self.content_container.refresh()
        else:
            ui.notify("Failed to fetch weather data", type="negative")
        
        self.loading = False
    
    # ========================================================================
    # UI RENDERING FUNCTIONS
    # ========================================================================
    def render_header(self):
        """Render header dengan search bar"""
        with ui.card().classes('w-full bg-gradient-to-r from-blue-500 to-purple-600 text-white shadow-lg'):
            with ui.row().classes('w-full items-center justify-between p-4'):
                ui.label('🌤️ Open Weather').classes('text-3xl font-bold')
                
                with ui.row().classes('items-center gap-2'):
                    search_input = ui.input(
                        placeholder='Enter city name (e.g., Jakarta, Bandung)...'
                    ).classes('w-64 bg-white text-gray-800 rounded-lg').props('outlined dense')
                    
                    ui.button(
                        'Search',
                        on_click=lambda: self.handle_search(search_input.value)
                    ).classes('bg-blue text-blue-600 font-semibold hover:bg-blue-50')
    
    def render_current_weather(self):
        """Render current weather section"""
        # Branching: Cek apakah ada data weather (IF-ELSE)
        if not self.current_weather:
            with ui.card().classes('w-full p-8 text-center'):
                ui.label('👆 Search for a city to see weather information').classes('text-xl text-gray-500')
            return
        
        weather = self.current_weather
        
        with ui.card().classes('w-full bg-gradient-to-br from-blue-400 to-blue-600 text-white shadow-xl'):
            with ui.column().classes('p-6 gap-4'):
                # City name and emoji
                with ui.row().classes('items-center gap-3'):
                    ui.label(weather.get_weather_emoji()).classes('text-6xl')
                    with ui.column().classes('gap-1'):
                        ui.label(weather.city_name).classes('text-4xl font-bold')
                        ui.label(weather.weather_condition).classes('text-xl opacity-90')
                
                # Temperature - large display
                ui.label(weather.format_temperature()).classes('text-7xl font-bold my-4')
                
                # Weather details grid
                with ui.grid(columns=3).classes('w-full gap-4 mt-4'):
                    # Humidity
                    with ui.card().classes('bg-white/20 p-4 text-center'):
                        ui.label('💧').classes('text-3xl')
                        ui.label(f'{weather.current_humidity}%').classes('text-2xl font-bold')
                        ui.label('Humidity').classes('text-sm opacity-75')
                    
                    # Wind Speed
                    with ui.card().classes('bg-white/20 p-4 text-center'):
                        ui.label('💨').classes('text-3xl')
                        ui.label(weather.format_wind_speed()).classes('text-2xl font-bold')
                        ui.label('Wind Speed').classes('text-sm opacity-75')
                    
                    # Sunrise/Sunset
                    with ui.card().classes('bg-white/20 p-4 text-center'):
                        ui.label('🌅').classes('text-3xl')
                        ui.label(f'{weather.sunrise_time}').classes('text-xl font-bold')
                        ui.label(f'🌇 {weather.sunset_time}').classes('text-xl font-bold mt-1')
    
    def render_forecast(self):
        """
        Render forecast section dengan LOOPING
        Demonstrasi LOOPING untuk menampilkan kartu forecast
        """
        # Branching: Cek apakah ada data forecast (IF-ELSE)
        if not self.current_weather or not self.current_weather.forecast_days:
            return
        
        ui.label('📅 5-Day Forecast').classes('text-2xl font-bold mt-6 mb-4')
        
        # LOOPING: Iterasi melalui forecast_days list untuk render cards
        with ui.grid(columns=5).classes('w-full gap-4'):
            # Loop through forecast days (LOOPING requirement)
            for day in self.current_weather.forecast_days:
                with ui.card().classes('p-4 text-center hover:shadow-xl transition-shadow'):
                    # Date
                    ui.label(day['date']).classes('font-semibold text-gray-700')
                    
                    # Weather emoji
                    emoji = self._get_forecast_emoji(day['weather_code'])
                    ui.label(emoji).classes('text-4xl my-2')
                    
                    # Temperature
                    ui.label(f"{day['temp_max']:.1f}°").classes('text-xl font-bold text-red-500')
                    ui.label(f"{day['temp_min']:.1f}°").classes('text-lg text-blue-500')
                    
                    # Condition
                    ui.label(day['condition']).classes('text-xs text-gray-500 mt-1')
    
    def render_temperature_chart(self):
        """Render temperature chart menggunakan ui.chart"""
        # Branching: Cek data availability (IF-ELSE)
        if not self.current_weather or not self.current_weather.forecast_days:
            return
        
        ui.label('📈 Temperature Trend').classes('text-2xl font-bold mt-6 mb-4')
        
        # Prepare chart data menggunakan LIST dan LOOPING
        labels = []
        max_temps = []
        min_temps = []
        
        # LOOPING: Extract data untuk chart (LOOPING + LIST requirement)
        for day in self.current_weather.forecast_days:
            labels.append(day['date'])
            max_temps.append(day['temp_max'])
            min_temps.append(day['temp_min'])
        
        # Chart configuration
        chart_data = {
            'title': {
                'text': f'Temperature Forecast - {self.current_weather.city_name}',
                'left': 'center'
            },
            'xAxis': {
                'type': 'category',
                'data': labels
            },
            'yAxis': {
                'type': 'value',
                'axisLabel': {
                    'formatter': '{value} °C'
                }
            },
            'series': [
                {
                    'name': 'Max Temp',
                    'type': 'line',
                    'data': max_temps,
                    'smooth': True,
                    'itemStyle': {'color': '#ef4444'},
                    'lineStyle': {'width': 3}
                },
                {
                    'name': 'Min Temp',
                    'type': 'line',
                    'data': min_temps,
                    'smooth': True,
                    'itemStyle': {'color': '#3b82f6'},
                    'lineStyle': {'width': 3}
                }
            ],
            'legend': {
                'data': ['Max Temp', 'Min Temp'],
                'top': 'bottom'
            },
            'tooltip': {
                'trigger': 'axis',
                'axisPointer': {
                    'type': 'cross'
                }
            }
        }
        
        ui.echart(chart_data).classes('w-full h-80')
    
    def create_refreshable_content(self):
        """Create refreshable content area using @ui.refreshable decorator"""
        @ui.refreshable
        def content():
            with ui.column().classes('w-full max-w-6xl mx-auto p-6 gap-6'):
                self.render_current_weather()
                self.render_forecast()
                self.render_temperature_chart()
                
                # Footer
                with ui.row().classes('w-full justify-center mt-8 text-gray-500 text-sm'):
                    ui.label('Powered by Open-Meteo API | Built with NiceGUI')
        
        return content


# ============================================================================
# MAIN APPLICATION ENTRY POINT
# ============================================================================
@ui.page('/')
async def index():
    """
    Main entry point untuk aplikasi.
    Client-Server ready: NiceGUI menjalankan sebagai web server.
    """
    # Initialize aplikasi (OOP - create instance)
    weather_app = WeatherApp()
    
    # Render header (static)
    weather_app.render_header()
    
    # Create refreshable content container
    weather_app.content_container = weather_app.create_refreshable_content()
    weather_app.content_container()
    
    # Load default city on startup
    default_city = "Jakarta"
    await weather_app.handle_search(default_city)


# ============================================================================
# SERVER STARTUP
# ============================================================================
if __name__ in {"__main__", "__mp_main__"}:
    """
    Server startup configuration.
    Aplikasi siap dijalankan sebagai web server.
    """
    ui.run(
        title="Weather Dashboard",
        port=8080,
        reload=False,
        show=True,
        dark=False
    )
