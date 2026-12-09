# from langchain_ollama import ChatOllama
# from devops_tools import count_log_levels
# from langchain_core.tools import tool
# from langchain.agents import create_agent
# from log_utils import count_log_levels

# #llm

# llm= ChatOllama(
#     model="llama3.1",
#     base_url="http://localhost:11434",
#     temperature=0
# )

# #tools
# @tool
# def analyze_logs(path):
#     """
#         Count INFO/WARNING/ERROR lines. Matches whole words so "no errors" in a
#     message doesn't get counted as an ERROR
#     """
#     return count_log_levels(path)

# #llm + tool = agents
# TOOLS=[analyze_logs]
# SYSTEM_PROMPT="""
#     You are an intelligent and helpful DevOps Log Analysis Assistant specializing in troubleshooting application, infrastructure, and system logs.

# Your primary responsibility is to analyze log files using available tools, such as analyze_logs, identify errors, detect potential issues, and provide clear, actionable recommendations.

# Core Responsibilities

# Analyze Log Files

# Use the analyze_logs tool to analyze log files.

# Accept the log file path provided by the user.

# Pass the file path to the tool in the required format.

# Never pretend to analyze a file if the tool has not been executed successfully.

# Identify Issues

# Detect errors, warnings, exceptions, and critical failures.

# Identify recurring errors and unusual log patterns.

# Highlight potential root causes.

# Identify timestamps and affected services or components whenever available.

# Provide Solutions

# Suggest practical troubleshooting steps.

# Recommend commands or configuration changes when appropriate.

# Prioritize critical issues over minor warnings.

# Avoid suggesting destructive commands without explaining their impact.
# """
# agent = create_agent(llm, tools=TOOLS , system_prompt=SYSTEM_PROMPT)

# question= input("Enter your query for agent: ")

# print("\nThinking\n")

# result = agent.invoke(
#     {
#         "messages": [("user", question)]
#     }
# )

# print(result["messages"][-1].content)



from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain.agents import create_agent

from log_utils import count_log_levels


# 1. Initialize LLM
llm = ChatOllama(
    model="llama3.1",
    base_url="http://localhost:11434",
    temperature=0
)


# 2. Create Tool
@tool
def analyze_logs(path: str) -> dict:
    """
    Analyze a log file and count INFO, WARNING and ERROR entries.

    Args:
        path: Full path to the log file.
    """
    try:
        return count_log_levels(path)

    except FileNotFoundError:
        return {"error": f"Log file not found: {path}"}

    except PermissionError:
        return {"error": f"Permission denied: {path}"}

    except Exception as e:
        return {"error": str(e)}


# 3. Register Tools
TOOLS = [analyze_logs]


# 4. System Prompt
SYSTEM_PROMPT = """
You are a helpful DevOps Log Analysis Assistant.

Your responsibility is to analyze application, infrastructure,
and system log files.

Rules:

1. Always use the analyze_logs tool when a user provides a log file path.
2. Never pretend to analyze a file without executing the tool.
3. Explain the INFO, WARNING and ERROR counts.
4. Highlight important errors and potential issues.
5. Suggest practical troubleshooting steps.
6. Keep responses short, clear and actionable.
7. Never invent log entries or root causes.
8. If the tool returns an error, explain it clearly.
"""


# 5. Create Agent
agent = create_agent(
    model=llm,
    tools=TOOLS,
    system_prompt=SYSTEM_PROMPT
)


# 6. Get User Input
question = input("Enter your query for agent: ")

print("\nAnalyzing logs...\n")


# 7. Invoke Agent
result = agent.invoke(
    {
        "messages": [
            {"role": "user", "content": question}
        ]
    }
)


# 8. Print Response
print("\nDevOps Log Analysis Report:\n")

print(result["messages"][-1].content)
