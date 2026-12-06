
from langchain.agents import create_agent
from langchain.tools import tool
from langchain.messages import HumanMessage
from models import gemini_model
from tools import search_web
import logging

# configuration for logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

# creating subagents
logging.info("initializing SubAgent1...")
subagent1 = create_agent(
    model=gemini_model,
    tools=[search_web],
    name="SubAgent1",
    system_prompt="You are a Research Agent. Search the web and collect relevant facts, recent developments, statistics and reliable sources about the given topic. Return structured research findings."
)

logging.info("initializing SubAgent2...")
subagent2 = create_agent(
    model=gemini_model,
    tools=[search_web],
    name="SubAgent2",
    system_prompt="You are an Analysis Agent. Analyze the given topic critically. Identify advantages, disadvantages, comparisons, limitations and gaps. Use web search whenever additional information is needed."
)

@tool
def delegate_to_subagent1(query: str) -> str:
    """Search the web for a given topic by delegating the task to SubAgent1 to do so"""
    logging.info(f"Delegating query to SubAgent1: {query}")
    response = subagent1.invoke({"messages":[HumanMessage(content=query)]})
    return response["messages"][-1].content


@tool
def delegate_to_subagent2(query: str) -> str:
    """Search the web for a given topic by delegating the task to SubAgent2 to do so"""
    logging.info(f"Delegating query to SubAgent2: {query}")
    response = subagent2.invoke({"messages":[HumanMessage(content=query)]})
    return response["messages"][-1].content
