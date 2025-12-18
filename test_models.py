from google import genai

API_KEY = "AIzaSyDoNkpww9ngpvqbK6ea8a1KveNlU3p3lXY"
client = genai.Client(api_key=API_KEY)

print("Listing available models...")
try:
    models = client.models.list()
    for model in models:
        print(f"- {model.name}")
except Exception as e:
    print(f"Error listing models: {e}")

# Try a simple generation
print("\nTrying to generate content...")
try:
    response = client.models.generate_content(
        model="gemini-1.5-flash-latest",
        contents="Hello, world!"
    )
    print("Success with gemini-1.5-flash-latest")
    print(response.text)
except Exception as e:
    print(f"Error: {e}")
