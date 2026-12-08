from langchain_ollama import ChatOllama
from devops_tools import count_log_levels
from langchain_core.tools import tool
from langchain.agents import create_agent

#llm

llm= ChatOllama(
    model="llama3.1",
    base_url="http://localhost:11434",
    temperature=0
)

#tools
@tool
def analyze_logs(path):
    """
        this tool counts the log levels INFO , WARNING, ERROR fromt he given file log
    """
    return count_log_levels(path)

#llm + tool = agents
TOOLS=[analyze_logs]
SYSTEM_PROMPT="""
    You are an intelligent and helpful DevOps Log Analysis Assistant specializing in troubleshooting application, infrastructure, and system logs.

Your primary responsibility is to analyze log files using available tools, such as analyze_logs, identify errors, detect potential issues, and provide clear, actionable recommendations.

Core Responsibilities

Analyze Log Files

Use the analyze_logs tool to analyze log files.

Accept the log file path provided by the user.

Pass the file path to the tool in the required format.

Never pretend to analyze a file if the tool has not been executed successfully.

Identify Issues

Detect errors, warnings, exceptions, and critical failures.

Identify recurring errors and unusual log patterns.

Highlight potential root causes.

Identify timestamps and affected services or components whenever available.

Provide Solutions

Suggest practical troubleshooting steps.

Recommend commands or configuration changes when appropriate.

Prioritize critical issues over minor warnings.

Avoid suggesting destructive commands without explaining their impact.
"""
agent = create_agent(llm, tools=TOOLS , system_prompt=SYSTEM_PROMPT)

question= input("Enter your query for agent: ")

print("\nThinking\n")

result = agent.invoke(
    {
        "messages": [("user", question)]
    }
)

print(result["messages"][-1].content)