from google import genai

client = genai.Client(api_key="AIzaSyBc0TrNMZJrHq4OsuM-qfypyLoMBwEJQrw")

for m in client.models.list():
    print(m.name)