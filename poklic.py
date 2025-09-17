import requests


baseUrl = "https://www.weatherapi.com/weather"

klic = requests.get(baseUrl)
print(klic)


print(klic.text)