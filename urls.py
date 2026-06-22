from django.contrib import admin
from django.urls import path,include
from wth import views
urlpatterns = [

    # path('home',views.home,name="home"),
    path('weather',views.weather_forecast_view,name='weather_forecast_view'),

]
