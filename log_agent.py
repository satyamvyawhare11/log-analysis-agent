# importing required things
from strands import Agent
from strands_tools import file_read
from strands.models.ollama import OllamaModel


# instructions for the AI agent
log_agent_prompt = """
You are an AI agent whose job is to read application log files.
You should understand INFO, WARNING and ERROR logs.
Your answers should be short and clear.
Think like a DevOps engineer while analyzing logs.
Do not assume anything outside the given logs.
Do not take any real action, only analyze and suggest.
"""


# connecting to local ollama model
model = OllamaModel(
    host="http://localhost:11434",
    model_id="llama3.2"
)


# creating the agent
log_agent = Agent(
    system_prompt=log_agent_prompt,
    model=model,
    tools=[file_read]
)


# asking agent to analyze logs
log_agent(
    "Read app.log and count how many INFO, WARNING and ERROR messages are present. Return only the counts."
)
