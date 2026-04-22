import os
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate
from tools.sentinel_tools import fetch_sentinel_incidents, update_incident_status
from tools.identity_tools import get_user_ad_details

load_dotenv()

# Initialize LLM (Anthropic Claude 3.5 Sonnet)
llm = ChatAnthropic(model="claude-3-5-sonnet-20240620", temperature=0)

# Define Tools
tools = [fetch_sentinel_incidents, get_user_ad_details, update_incident_status]

# Define Prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a Security Operations Center (SOC) Triage Assistant. "
               "Your goal is to investigate Sentinel alerts, check user context in AD, "
               "and draft a high-quality incident response."),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}"),
])

# Create Agent
agent = create_tool_calling_agent(llm, tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

if __name__ == "__main__":
    query = "Check Sentinel for new alerts and triage the most recent one."
    agent_executor.invoke({"input": query})