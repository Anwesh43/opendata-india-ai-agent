from pydantic_ai import Agent 
from dotenv import load_dotenv
from prompts.opendata_system_prompt import SYSTEM_PROMPT
from tools.opendata_tools import getIndiaOpenDataForResource, getOpenDataResourceId, getOpenDataResourceKeys
import os

load_dotenv()

agent = Agent(
    model = "openai-chat:gpt-5.5",
    system_prompt = SYSTEM_PROMPT",
    tools = [getIndiaOpenDataForResource, getOpenDataResourceId, getOpenDataResourceKeys]
)

async def queryOpenData(prompt : str):
    async with agent.run_stream(prompt) as result:
        async for token in result.stream_text(delta=True):
            print(token, end = "")