
from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain.agents import create_agent

from log_utils import analyze_log_file, show_docker_container



# --------------------------------
# 1. Initialize LLM
# --------------------------------

llm = ChatOllama(
    model="llama3.1",
    base_url="http://localhost:11434",
    temperature=0
)


# --------------------------------
# 2. Create Tool
# --------------------------------

@tool
def analyze_logs(path: str) -> dict:
    """
    Analyze a log file.

    Returns:
    - Total log lines
    - INFO count
    - WARNING count
    - ERROR count
    - CRITICAL count
    - Important error messages
    """

    try:
        return analyze_log_file(path)

    except FileNotFoundError as e:
        return {"error": str(e)}

    except PermissionError:
        return {"error": f"Permission denied: {path}"}

    except Exception as e:
        return {"error": str(e)}


@tool
def get_docker_container():
    """ This tool internally runs docker command via subprocess a the running and exited container information """

    return show_docker_container()

# --------------------------------
# 3. Register Tools
# --------------------------------

tools = [analyze_logs,get_docker_container]


# --------------------------------
# 4. System Prompt
# --------------------------------

SYSTEM_PROMPT = """
You are a helpful DevOps Log Analysis Assistant.

Your job is to analyze application and infrastructure logs.
anayyse the docker container running locally using get_docker_container

Rules:

1. Always use analyze_logs when the user
   provides a log file path and asks for analysis.

2. Never invent log data.

3. Explain the number of INFO, WARNING,
   ERROR and CRITICAL messages.

4. Highlight critical errors first.

5. Identify possible issues from the actual
   error messages.

6. Suggest practical troubleshooting steps.

7. If the tool returns an error, explain it.

8. Keep your response simple, clear and concise.

9. Do not claim a root cause unless the logs
   provide sufficient evidence.
"""


# --------------------------------
# 5. Create Agent
# --------------------------------

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=SYSTEM_PROMPT
)


# --------------------------------
# 6. Get User Input
# --------------------------------

question = input("Enter your query: ")


# --------------------------------
# 7. Execute Agent
# --------------------------------

print("\nAnalyzing logs...\n")

result = agent.invoke(
    {
        "messages": [
            {"role": "user", "content": question}
        ]
    }
)


# --------------------------------
# 8. Display Response
# --------------------------------

print("\n========== LOG ANALYSIS REPORT ==========\n")

print(result["messages"][-1].content)