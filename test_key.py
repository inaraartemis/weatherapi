import requests

API_KEY = "387d6543a9709c2e774f17f811d5bd18"

url = f"https://api.openweathermap.org/data/2.5/weather?q=Mumbai&appid={API_KEY}&units=metric"

response = requests.get(url)

print("Status:", response.status_code)
print("Response:", response.text)