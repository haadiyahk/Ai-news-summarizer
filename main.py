import os
from dotenv import load_dotenv  
from langchain.chat_models import init_chat_model
import requests 
from send_news_mail import send_email

load_dotenv()  # Load environment variables from .env file

api_key = os.getenv("NEWSAPI_API_KEY2") 
GOOGLE_API_KEY = os.getenv("API_KEY")  # Get API key from environment variable


url = "https://newsapi.org/v2/top-headlines?"\
    "country=us&"\
    "category=entertainment&"\
    f"apiKey={api_key}&"\
    "language=en&"\
    "pageSize=8&"\
    "sortBy=publishedAt"

#make req
request= requests.get(url)

#dict for data 
content= request.json()
articles= content["articles"]
print(articles)   #prints he entire list of article dictionaries.

#AI Summarizing the news 
model = init_chat_model(model="gemini-2.5-flash",
                        model_provider="google-genai",
                        api_key=GOOGLE_API_KEY)

prompt = f"""
You are a news summarizer.
Write a short paragraph analyzing the news.
Add another paragraph telling the reader how it affects the stock market.
Here are the news articles:
{articles}
"""
response= model.invoke(prompt)
response_str=response.content

# print(body)
body = "Subject: News Summary\n\n" + response_str + "\n\n"

body = body.encode("utf-8")
send_email(message=body)