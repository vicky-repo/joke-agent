import requests
import os

def get_joke():
    API_URL = "https://v2.jokeapi.dev/joke/Any?type=single"
    response = requests.get(API_URL)
    if response.status_code == 200:
        data = response.json()
        return data['joke']
    else:
        return "Failed to fetch a joke."
    
print(get_joke())