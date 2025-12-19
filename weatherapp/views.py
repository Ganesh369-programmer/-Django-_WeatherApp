from django.shortcuts import render
from django.contrib import messages
import requests
import datetime

# Create your views here.
def home(request):

    if 'city' in request.POST:
        city = request.POST['city']
    else:
        city = 'indore'


    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid=2401f6a6d2294025743549aadc258a5a"

    PARAMS = {'units' : 'metric'}
    

     
    
# requests.get() sends request to weather API
# API responds with data
# .json() converts response into Python dictionary

# 📌 Example response:
# {
#   "weather": [{"description": "clear sky", "icon": "01d"}],
#   "main": {"temp": 30.5}
# }
    
    API_KEY = 'AIzaSyAYBBQ0nPSEqC_55B1muyoInT6CWVQRUi8'
    SEARCH_ENGINE_ID = '95c5818097dd84f4d'

    query = city + "1920x1080"
    page = 1
    start = (page - 1) * 10 + 1
    searchType = 'image'
    city_url = f"https://www.googleapis.com/customsearch/v1?key={API_KEY}&cx={SEARCH_ENGINE_ID}&q={query}&start={start}&searchType={searchType}&imgSize=xlarge"

    # fetch image search results separately (weather API doesn't return 'items')
    try:
        search_response = requests.get(city_url).json()
    except Exception:
        search_response = {}

    search_items = search_response.get('items') or []
    image_url = ''
    if isinstance(search_items, list) and len(search_items) > 1 and isinstance(search_items[1], dict):
        image_url = search_items[1].get('link', '')
    

    try:
        data = requests.get(url, PARAMS).json()
        description = data['weather'][0]['description']
        icon = data['weather'][0]['icon']
        temp = data['main']['temp']

        day = datetime.date.today()

        context = {
            'description' : description,
            'icon' : icon ,
            'temp' : temp ,
            'day' : day,
            'city' : city,
            'exception_occurred':False ,
            'image_url':image_url,
        }

        return render(request , 'weatherapp/index.html' , context )
    except:
        exception_occurred = True
        messages.error(request , "Entered Data is not Valid ")
        day = datetime.date.today()

        context = {
            'description' : 'Clear sky',
            'icon' : '01d' ,
            'temp' : 25 ,
            'day' : day,
            'city' : 'indore',
            'exception_occurred' : exception_occurred ,
             
        }

        return render(request , 'weatherapp/index.html' , context )