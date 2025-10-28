from dotenv import load_dotenv

load_dotenv()

from langchain_core.messages import HumanMessage
from langchain_tavily import TavilySearch
from openai import APIConnectionError
from httpx import ConnectError
from agent import Agent
from model import model
from prompt import prompt

tool = TavilySearch(max_results=4)
print(type (tool))
print(tool.name)

abot = Agent(model, [tool], system=prompt)

query = "Who won the super bowl in 2024? In what state is the winning team headquarters located? \
What is the GDP of that state? Answer each question." 

messages = [HumanMessage(content=query)]
try:
    result = abot.graph.invoke({'messages': messages})
except (APIConnectionError, ConnectError) as err:
    print(f"OpenAI or Tavily connection error: {err}")
else:
    print("Final Result:")
    print(result['messages'][-1].content)
