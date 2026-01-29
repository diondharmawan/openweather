FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy file dependency dulu (biar cache Docker efisien)
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy semua file project
COPY . .

# Expose port NiceGUI
EXPOSE 8080

# Jalankan aplikasi
CMD ["python", "weather_app.py"]
