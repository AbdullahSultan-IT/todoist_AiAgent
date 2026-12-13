# Todoist assistant

A command-line experiment in connecting a language model to a real task list. Gemini interprets the request and a LangChain agent chooses a Python function to call through the Todoist API.

## Example session

- “Add a task to review Linux file permissions tomorrow.”
- “Show my tasks.”

Adding a task changes the connected Todoist account. Use a test project or account while experimenting.

## Implementation

[main.py](main.py) defines the tools and keeps conversation history in memory until the process exits. It reads `TODOIST_API_KEY` and `GEMINI_API_KEY` from the environment or a local `.env` file.

The original prototype uses the LangChain AgentExecutor API, langchain-google-genai, python-dotenv and todoist-api-python. Dependency versions are unpinned.
