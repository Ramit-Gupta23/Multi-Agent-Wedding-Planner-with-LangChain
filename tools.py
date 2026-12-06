
from langchain.tools import tool
from tavily import TavilyClient
from dotenv import load_dotenv
import logging
import os

# configuration for logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

load_dotenv()
tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))


@tool
def search_web(topic: str) -> str:
    """Search the web for a given topic and return the results."""
    logging.info(f"Searching the web for topic: {topic}")
    return str(tavily_client.search(query=topic))
