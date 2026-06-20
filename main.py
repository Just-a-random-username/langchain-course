from dotenv import load_dotenv
import os
# from agent.agent import Agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_core.prompts import PromptTemplate
from langchain_nvidia_ai_endpoints import ChatNVIDIA
from langchain.agents import create_agent
from tavily import TavilyClient
from langchain_tavily import TavilySearch

load_dotenv()



@tool
def search(query: str)->str:
    """
    Tool to search internet
    Args :
        Query -> Query to search
    Returns :
        Search result
    """
    print(f"Searching for {query}")

llm = ChatNVIDIA()
tools = [search,TavilySearch()]
agent = create_agent(model = llm, tools=tools)




def main():
    result = agent.invoke({"messages":HumanMessage(content="What is the weather in Tokyo?")})
    print(result)
    
if __name__ == "__main__":
    main()
