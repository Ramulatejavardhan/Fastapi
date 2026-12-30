import requests
url="https://jsonplaceholder.typicode.com/users"
result=requests.get(url)
data=result.json()
print(data)