from google import genai
from dotenv import load_dotenv
import os

# Load the .env file
load_dotenv()

# Create the client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Generate a response
response = client.models.generate_content(
    model="gemini-3.1-flash-live-preview",
    contents="Hello! Introduce yourself as a Student AI Mentor."
)

print(response.text)