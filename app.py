from dotenv import load_dotenv

load_dotenv()

from langchain_core.messages import HumanMessage
from langchain_tavily import TavilySearch
from openai import APIConnectionError
from httpx import ConnectError
from agent import Agent
from model import model
from prompt import prompt
from memory import memory

tool = TavilySearch(max_results=4)
print(type (tool))
print(tool.name)

abot = Agent(model, [tool], checkpointer=memory, system=prompt)

query = "What is the weather in sf?" 

messages = [HumanMessage(content=query)]

config = {"configurable": {"thread_id": "1"}}

try:
    for event in abot.graph.stream({"messages": messages}, config):
        for v in event.values():
            print(v['messages'])
    result = abot.graph.invoke({'messages': messages}, config)
except (APIConnectionError, ConnectError) as err:
    print(f"OpenAI or Tavily connection error: {err}")
else:
    print("Final Result:")
    print(result['messages'][-1].content)

# messages = [HumanMessage(content="What about phoenix?")]
# config = {"configurable": {"thread_id": "1"}}
# for event in abot.graph.stream({"messages": messages}, config):
#     for v in event.values():
#         print(v['messages'])
        
# messages = [HumanMessage(content="Which one is warmer?")]
# config = {"configurable": {"thread_id": "1"}}
# for event in abot.graph.stream({"messages": messages}, config):
#     for v in event.values():
#         print(v['messages'])