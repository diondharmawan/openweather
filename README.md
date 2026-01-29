# 🌤️ Weather Dashboard Application

Aplikasi web cuaca modern yang dibangun dengan **NiceGUI Framework** menggunakan Python. Menampilkan data cuaca real-time dan prakiraan 5 hari menggunakan API Open-Meteo (gratis, tanpa API key).

## ✨ Fitur Utama

- 🎯 **Object-Oriented Programming (OOP)**: Arsitektur yang bersih dengan class `WeatherData` dan `WeatherApp`
- 🌍 **Geocoding**: Cari cuaca dengan nama kota (Jakarta, Bandung, Surabaya, dll)
- 📊 **Dashboard Interaktif**: UI modern dengan Tailwind CSS
- 🌡️ **Data Lengkap**: Suhu, kelembapan, kecepatan angin, sunrise/sunset
- 📅 **Forecast 5 Hari**: Kartu prediksi cuaca dalam grid layout
- 📈 **Grafik Suhu**: Visualisasi trend suhu dengan chart interaktif
- 🎨 **Modern UI**: Gradient cards, hover effects, responsive design

## 🛠️ Teknologi

- **Framework**: NiceGUI (Python web framework)
- **API**: Open-Meteo (free weather API)
- **Geocoding**: Geopy/Nominatim
- **HTTP Client**: HTTPX (async support)
- **Styling**: Tailwind CSS

## 📦 Instalasi

### 1. Clone atau Download Project

```bash
cd /var/home/diondharmawan/Downloads/my-project
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

Atau install manual:

```bash
pip install nicegui httpx geopy
```

## 🚀 Cara Menjalankan

Jalankan aplikasi dengan perintah:

```bash
python weather_app.py
```

Aplikasi akan otomatis membuka browser di: **http://localhost:8080**

## 💻 Penggunaan

1. **Default City**: Aplikasi akan load dengan data cuaca Jakarta secara default
2. **Search City**: Ketik nama kota di search bar (contoh: "Bandung", "Surabaya", "Bali")
3. **Klik Search**: Tekan tombol "Search" atau Enter
4. **View Data**: Lihat cuaca saat ini, forecast 5 hari, dan grafik suhu

## 📋 Struktur Kode

### Class Structure (OOP)

- **`WeatherData`**: Data class untuk struktur data cuaca
  - Properties: city_name, temperature, humidity, wind_speed, forecast_days, dll
  - Methods: format_temperature(), format_wind_speed(), get_weather_emoji()

- **`WeatherApp`**: Main application class
  - Methods: 
    - `geocode_city()`: Convert city name ke koordinat
    - `fetch_weather_data()`: Fetch data dari Open-Meteo API
    - `handle_search()`: Handle user search
    - `render_*()`: UI rendering functions

### Fitur Python yang Diimplementasikan

✅ **OOP (Object-Oriented Programming)**
- Class `WeatherData` dan `WeatherApp`
- Encapsulation, methods, properties

✅ **Looping (Perulangan)**
- Loop untuk menampilkan list forecast cards
- Loop untuk memproses data chart

✅ **Branching (Percabangan)**
- If-else untuk error handling
- If-elif-else untuk interpretasi weather code
- Conditional logic untuk validasi

✅ **Functions**
- `geocode_city()`: Geocoding function
- `fetch_weather_data()`: API call function  
- `_format_time()`, `_format_date()`: String manipulation functions
- `_interpret_weather_code()`: Weather code interpreter

✅ **Lists**
- `forecast_days`: List untuk menyimpan forecast data
- List processing untuk chart data

✅ **String Manipulation**
- Format temperature, wind speed
- Format dates dan times
- Clean dan process input strings

## 🌐 API yang Digunakan

### Open-Meteo API
- **URL**: https://api.open-meteo.com/v1/forecast
- **Free**: Tidak perlu API key
- **Data**: Current weather, daily forecast, sunrise/sunset

### Nominatim Geocoding
- **Service**: OpenStreetMap Nominatim
- **Free**: Tidak perlu API key
- **Function**: Convert city name → coordinates

## 📸 Screenshot

Dashboard menampilkan:
- 🔍 Search bar untuk input kota
- 🌡️ Suhu saat ini (large display)
- 💧 Humidity (kelembapan)
- 💨 Wind speed (kecepatan angin)
- 🌅 Sunrise & sunset time
- 📅 5-day forecast cards
- 📈 Temperature trend chart

## 🎨 Design Features

- **Gradient Backgrounds**: Modern gradient dari blue ke purple
- **Card-based Layout**: Clean card design dengan shadow
- **Responsive Grid**: Forecast cards dalam grid 5 kolom
- **Hover Effects**: Cards dengan hover shadow transition
- **Weather Emojis**: Visual indicators untuk kondisi cuaca
- **Tailwind CSS**: Utility-first CSS framework

## 🔧 Troubleshooting

### Port sudah digunakan
Jika port 8080 sudah digunakan, edit `weather_app.py` bagian akhir:
```python
ui.run(
    title="Weather Dashboard",
    port=8081,  # Ganti port di sini
    ...
)
```

### Geocoding tidak bekerja
- Pastikan koneksi internet aktif
- Coba city name yang lebih spesifik (contoh: "Jakarta, Indonesia")

### API timeout
- Check koneksi internet
- Open-Meteo API mungkin sedang down, coba lagi nanti

## 📝 License

MIT License - Free to use and modify

## 👨‍💻 Author

Weather App Team

---

**Enjoy your weather dashboard! 🌤️**
