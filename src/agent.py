from langchain_openai import ChatOpenAI
from langchain.agents import create_openai_functions_agent, AgentExecutor
from langchain import hub
from src.tools import get_product_trends, query_catalog

def initialize_agent():
    llm = ChatOpenAI(model="gpt-4-turbo", temperature=0)
    
    # Define the tools the agent can use
    tools = [get_product_trends, query_catalog]
    
    # Get the prompt template from LangChain Hub
    prompt = hub.pull("hwchase17/openai-functions-agent")
    
    agent = create_openai_functions_agent(llm, tools, prompt)
    return AgentExecutor(agent=agent, tools=tools, verbose=True)