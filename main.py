import os
import asyncio
from dotenv import load_dotenv
from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, RunConfig

# Load .env
load_dotenv()

openrouter_api_key = os.getenv("OPENROUTER_API_KEY")
if not openrouter_api_key:
    raise ValueError("OPENROUTER_API_KEY not set in .env file")

# OpenRouter client
external_client = AsyncOpenAI(
    api_key=openrouter_api_key,
    base_url="https://openrouter.ai/api/v1"
)

# Select model (you can replace with any available OpenRouter model)
model = OpenAIChatCompletionsModel(
    model="deepseek/deepseek-r1-0528:free",   # Example model
    openai_client=external_client
)

config = RunConfig(
    model=model,
    model_provider=external_client,
    tracing_disabled=True
)
#Define Agent
agent = Agent(
    name ="Writer Agent",
    instructions="You are a writer agent.Generate stories,poems,eassy etc."
)
  

# Async function to run chat completion

response = Runner.run_sync(
    agent ,
    input="write a shrot essay on AI in simple English. ",
    run_config=config
)
print(response)


