import os

from langchain_openai import ChatOpenAI

model_name = os.getenv("OPENAI_MODEL", "gpt-4")
model = ChatOpenAI(model=model_name)
