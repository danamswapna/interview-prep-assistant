from dotenv import load_dotenv
from google import genai
from google.genai import types

print("1. Starting")
load_dotenv()
client = genai.Client(http_options=types.HttpOptions(timeout=120000))

print("2. Sending to Gemini, please wait")
interaction = client.interactions.create(
      model="gemini-3.5-flash-lite",
    input="In two simple sentences, what is a mock interview?",
)
print("3. Reply:", interaction.output_text)