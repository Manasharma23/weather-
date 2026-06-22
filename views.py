#
# import requests
#
# # Put your real 32-character API key here
# api_key = "f79b5c25208266f735764a8b2773646b"
#
# city = input("Enter the name of the city: ")
# dt_txt=input("Enter the date in MM/DD/YYYY: between the present day to upcoming 5 days: ")
# time=input("choose between 00:00,03:00,06:00,09:00,12:00,15:00,18:00,21:00" )
# # Added metric units so the temperature makes sense (°C)
# url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={api_key}&units=metric"
#
#
# def fetch_weather_forecast():
#     response = requests.get(url)
#
#     # If the API key is wrong or city is not found, handle it immediately
#     if response.status_code != 200:
#         raise Exception(f"Failed to fetch data. Server responded with: {response.text}")
#
#     data = response.json()
#
#     # Check if 'list' and 'city' exist in the OpenWeather Map response
#     if "list" in data and "city" in data:
#         # OpenWeather returns a list of forecast intervals. Index [0] is the closest upcoming forecast.
#
#         first_forecast = data['list'][0]
#
#         # Extract variables using proper dictionary brackets ['key']
#         city_name = data['city']['name']
#         country = data['city']['country']
#         feels_like = first_forecast['main']['feels_like']
#
#         # Use .get() for sea_level because it is not available for all cities
#         sea_level = first_forecast['main'].get('sea_level', 'N/A')
#
#         return city_name, country, feels_like, sea_level
#     else:
#         raise Exception("Unexpected data structure received from API")
#
#
# try:
#     city_name, country, feels_like, sea_level = fetch_weather_forecast()
#     print("\n--- FORECAST DATA ---")
#     print(f"City: {city_name}")
#     print(f"Country: {country}")
#     print(f"Feels Like: {feels_like}°C")
#     print(f"Sea Level Pressure: {sea_level} hPa")
# except Exception as e:
#     print(e)
# import datetime
# import requests
#
# # Put your real 32-character API key here
# api_key = "5f72f4848a741f177abf3eb1b51489ad"
#
# city = input("Enter city name: ")
# print("\n--- Available Dates (Today + 5 Days) ---")
# # Print the next 6 days so the user knows what format to type
# today = datetime.date.today()
# for i in range(6):
#     future_date = today + datetime.timedelta(days=i)
#     print(future_date.strftime("%Y-%m-%d"))
#
# target_date = input("\nEnter a date from above (YYYY-MM-DD): ").strip()
# target_hour = input(
#     "Enter hour (00, 03, 06, 09, 12, 15, 18, 21): "
# ).strip()
#
# # Ensure hour format matches API format (e.g., "12" -> "12:00:00")
# formatted_time = f"{target_hour.zfill(2)}:00:00"
#
# # Build target string to search for in 'dt_txt' (e.g., "2026-06-11 12:00:00")
# search_timestamp = f"{target_date} {formatted_time}"
#
# url= f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={api_key}&units=metric"
#
# def fetch_specific_forecast():
#     response = requests.get(url)
#
#     if response.status_code != 200:
#         raise Exception(f"API Error: {response.text}")
#
#     data = response.json()
#     forecast_list = data.get("list", [])
#
#     # Loop through all 40 timeline blocks sent by the API
#     for forecast in forecast_list:
#         # dt_txt contains the string date/time representation from OpenWeather Map
#         if forecast["dt_txt"] == search_timestamp:
#             return {
#                 "city": data["city"]["name"],
#                 "country": data["city"]["country"],
#                 "temp": forecast["main"]["temp"],
#                 "feels_like": forecast["main"]["feels_like"],
#                 "sea_level": forecast["main"].get("sea_level", "N/A"),
#                 "description": forecast["weather"][0]["description"],
#             }
#
#     # If the loop finishes without finding a match
#     return None
#
#
# try:
#     match = fetch_specific_forecast()
#
#     if match:
#         print(f"\n--- Weather for {match['city']}, {match['country']} ---")
#         print(f"Date/Time: {search_timestamp}")
#         print(f"Condition: {match['description'].title()}")
#         print(f"Temperature: {match['temp']}°C")
#         print(f"Feels Like: {match['feels_like']}°C")
#         print(f"Sea Level Pressure: {match['sea_level']} hPa")
#     else:
#         print(
#             f"\n[!] No forecast found for {search_timestamp}. (Note: OpenWeatherMap provides data starting from the current hour forward)."
#         )
#
# except Exception as e:
#     print(e)
# api_key = "5f72f4848a741f177abf3eb1b51489ad"
import datetime
import os  # Added for accessing system environment variables
from django.shortcuts import render
import requests
from dotenv import load_dotenv  # Added to load the .env file

# Load environment variables from the .env file
load_dotenv()

# Securely retrieve the API key from the environment
api_key = os.getenv("api_key")



def weather_forecast_view(request):
    weather_data = None
    error_message = None

    # 1. Generate lists of valid dates and hours for the HTML dropdown menus
    today = datetime.date.today()
    available_dates = [
        (today + datetime.timedelta(days=i)).strftime("%Y-%m-%d")
        for i in range(6)
    ]
    available_hours = ["00", "03", "06", "09", "12", "15", "18", "21"]

    # Set default selections for the page load
    city = "London"
    selected_date = available_dates[0]
    selected_hour = "12"

    if request.method == "POST":
        city = request.POST.get("city", city).strip()
        selected_date = request.POST.get("date", selected_date)
        selected_hour = request.POST.get("hour", selected_hour)

    # 2. Format the user inputs to match the API's 'dt_txt' format
    formatted_time = f"{selected_hour.zfill(2)}:00:00"
    search_timestamp = f"{selected_date} {formatted_time}"

    url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={api_key}&units=metric"

    try:
        response = requests.get(url, timeout=5)

        if response.status_code == 200:
            data = response.json()
            forecast_list = data.get("list", [])

            # 3. Conveyor belt loop checks for the specific timestamp match
            for forecast in forecast_list:
                if forecast["dt_txt"] == search_timestamp:
                    weather_data = {
                        "city": data["city"]["name"],
                        "country": data["city"]["country"],
                        "temp": forecast["main"]["temp"],
                        "feels_like": forecast["main"]["feels_like"],
                        "humidity": forecast["main"]["humidity"],
                        "description": forecast["weather"][0]["description"],
                        "icon": forecast["weather"][0]["icon"],
                        "timestamp": search_timestamp,
                    }
                    break  # Stop looking once found!

            if not weather_data:
                error_message = f"No forecast data available for {search_timestamp}. (Note: Data starts from the current hour forward)."
        else:
            error_message = f"City '{city}' not found or API error."

    except requests.exceptions.ConnectionError:
        error_message = (
            "Network error: Unable to connect to the weather service."
        )
    except requests.exceptions.RequestException:
        error_message = "Weather service is currently experiencing issues."

    # 4. Pack everything into context for the template
    context = {
        "weather": weather_data,
        "error": error_message,
        "dates": available_dates,
        "hours": available_hours,
        "current_city": city,
        "current_date": selected_date,
        "current_hour": selected_hour,
    }
    return render(request, "weather.html", context)















