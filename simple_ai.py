import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()  # Load environment variables from .env file

GOOGLE_API_KEY = os.getenv("API_KEY")  # Get API key from environment variable

model = init_chat_model(model="gemini-2.5-flash",
                        model_provider="google-genai",
                        api_key=GOOGLE_API_KEY)

response= model.invoke("What is the capital of France?")    
response_str=response.content

print(response_str)
