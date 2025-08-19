import os
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
groq_key = os.environ["groq_news_api_key"]

model_name = "openai/gpt-oss-20b"
llm = ChatGroq(api_key=groq_key, model_name=model_name, max_tokens=300)

# llm.invoke(input="what is your name")
