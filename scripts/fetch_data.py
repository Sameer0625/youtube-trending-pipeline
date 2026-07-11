import requests

API_KEY = "AIzaSyC0wMLfkcxIq_56m2ye-AVUb81egD4YcNc"

url = (
    f"https://www.googleapis.com/youtube/v3/videos"
    f"?part=snippet,statistics"
    f"&chart=mostPopular"
    f"&regionCode=IN"
    f"&maxResults=50"
    f"&key={API_KEY}"
)

response = requests.get(url)

with open("raw/trending.json", "w") as file:
    file.write(response.text)

print("Data saved successfully!")