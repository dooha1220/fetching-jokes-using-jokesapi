import requests

url = "https://v2.jokeapi.dev/joke/Programming"
response = requests.get(url)
data = response.json()

if data.get("type") == "single":
    print(f"Joke: {data['joke']}")
elif data.get("type") == "twopart":
    print(f"Setup: {data['setup']}")
    print(f"Punchline: {data['delivery']}")
import requests

url = "https://v2.jokeapi.dev/joke/Programming"
response = requests.get(url)
data = response.json()

if data.get("type") == "single":
    print(f"Joke: {data['joke']}")
elif data.get("type") == "twopart":
    print(f"Setup: {data['setup']}")
    print(f"Punchline: {data['delivery']}")
