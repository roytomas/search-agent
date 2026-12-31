from dotenv import load_dotenv
import os

import truststore
truststore.inject_into_ssl()

load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from tavily import TavilyClient

tavily = TavilyClient()

@tool
def search(query: str) -> str:
    # Implement the search logic here
    """
    Tool that searches over internet
    Args:
        query: The query to search for.
    Returns:
        The search results.
    """
    print(f"Searching for: {query}")
    return tavily.search(query = query)

llm = ChatOpenAI(model="gpt-6.2-sol")
tools = [search]
agent = create_agent(model=llm, tools=tools)

def main():
    print("Hello from langchain course...")
    result = agent.invoke({"messages": [HumanMessage(content="Search for 3 jobs for AI engineer in canada on linkedin and list their details?")]})
    print(result)

if __name__ == "__main__":
    main()