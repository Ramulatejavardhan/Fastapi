import requests
url = "https://v2.jokeapi.dev/joke/Any?type=single"
response = requests.get(url)
data = response.json()
print(data["joke"])