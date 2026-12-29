from dotenv import load_dotenv
import os

load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI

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
    return "Tokyo weather is sunny"

llm = ChatOpenAI(model="gpt-6.2-sol")
tools = [search]
agent = create_agent(model=llm, tools=tools)

def main():
    result = agent.invoke({"messages": [HumanMessage(content="What's the weather in Tokyo?")]})
    print(f"Agent result: {result}")

if __name__ == "__main__":
    main()