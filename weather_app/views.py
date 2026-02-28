
import requests
from django.shortcuts import render
from datetime import datetime

API_KEY = "61f06229ca274535900113107262802"  # WeatherAPI

def weather_view(request):
    city = request.GET.get('city', 'Tashkent')
    url = f"http://api.weatherapi.com/v1/forecast.json?key={API_KEY}&q={city}&days=7&aqi=no&alerts=no"

    try:
        response = requests.get(url, timeout=10)
        data = response.json()


        current = data['current']
        location = data['location']
        forecast_days = data['forecast']['forecastday']


        now = datetime.now()
        current_date = now.strftime("%Y-%m-%d")
        current_time = now.strftime("%H:%M:%S")


        weekly_forecast = []
        for day in forecast_days:
            day_data = {
                'date': day['date'],
                'condition': day['day']['condition']['text'],
                'icon': day['day']['condition']['icon'],
                'max_temp': day['day']['maxtemp_c'],
                'min_temp': day['day']['mintemp_c'],
                'avg_humidity': day['day']['avghumidity'],
                'max_wind': day['day']['maxwind_kph']
            }
            weekly_forecast.append(day_data)

        weather_data = {
            'city': location['name'],
            'country': location['country'],
            'temperature': current['temp_c'],
            'condition': current['condition']['text'],
            'humidity': current['humidity'],
            'wind_kph': current['wind_kph'],
            'icon': current['condition']['icon'],
            'date': current_date,
            'time': current_time,
            'weekly_forecast': weekly_forecast
        }

    except Exception as e:
        weather_data = {
            'error': f"Havo ma'lumotini olishda xatolik yuz berdi: {e}"
        }

    return render(request, 'weather.html', {'weather': weather_data})