from fastapi import FastAPI, Body
from ollama import Client
import requests

app = FastAPI()
client = Client(host="http://localhost:11434")

def get_weather(city: str):
    url = f"https://wttr.in/{city.lower()}?format=%C+%t"
    response = requests.get(url)
    if response.status_code == 200:
        return f"The weather in {city} is {response.text.strip()}"
    return "Couldn't fetch weather info."

@app.post("/chat")
def chat(message: str = Body(...)):
    if "weather" in message.lower():
        city = message.split()[-1]  # last word as city name
        return {"response": get_weather(city)}

    response = client.chat(
        model="gemma3:270m",
        messages=[{"role": "user", "content": message}]
    )

    return {"response": response["message"]["content"]}
