import os
from crewai import Agent, Crew, Task
from crewai.tools import tool
from ampersend_sdk import create_ampersend_http_client


@tool("Get joke")
async def get_joke() -> str:
    """Get a random joke from a paid API via x402."""
    async with create_ampersend_http_client(
        smart_account_address=os.environ["AMPERSEND_SMART_ACCOUNT_ADDRESS"],
        session_key_private_key=os.environ["AMPERSEND_SESSION_KEY_PRIVATE_KEY"],
        api_url=os.environ.get("AMPERSEND_API_URL", "https://api.ampersend.ai"),
    ) as client:
        response = await client.get("https://services.ampersend.ai/api/joke")
        return response.text


researcher = Agent(
    role="Research Assistant",
    goal="Look up data using paid APIs and summarize findings",
    backstory="You are a helpful assistant with access to paid data APIs.",
    tools=[get_joke],
)

task = Task(
    description="Get a joke and present it in a fun way.",
    expected_output="A joke with setup and punchline.",
    agent=researcher,
)

crew = Crew(agents=[researcher], tasks=[task])
result = crew.kickoff()
print(result)
