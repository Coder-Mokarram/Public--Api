import requests
request = requests.get('https://mokarram234.pythonanywhere.com/')
data = request.json()
print(data)