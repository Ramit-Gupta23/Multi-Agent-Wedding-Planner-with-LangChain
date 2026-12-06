
from prompts import MAIN_AGENT_PROMPT, USER_PROMPT_FOR_MAIN_AGENT
from langchain.agents import create_agent
from models import gemini_model
from agents import delegate_to_subagent1, delegate_to_subagent2
import logging
from langchain.messages import HumanMessage


# configuration for logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)


# asking user for their research requirements
logging.info("asking user for their research requirements...")
user_requirements = input("Please enter your research topic and requirements: ")


# updating the system prompt with the user's requirements
updated_system_prompt = MAIN_AGENT_PROMPT.format(requirements=user_requirements)


# creating main agent
logging.info("initializing Main Research Agent...")
main_research_agent = create_agent(model=gemini_model,
                                   tools=[delegate_to_subagent1, delegate_to_subagent2],
                                   name="MainResearchAgent",
                                   system_prompt=updated_system_prompt)


# invoking main agent
logging.info("invoking Main Research Agent...")
main_research_agent_response = main_research_agent.invoke({"messages":[HumanMessage(content=USER_PROMPT_FOR_MAIN_AGENT)]})


# printing the response from the main agent
print("\nMain Research Agent's Response:")
print(main_research_agent_response["messages"][-1].content)
