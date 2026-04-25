from agno.agent import Agent
from agno.models.google import Gemini
from dotenv import load_dotenv

load_dotenv()

model = Gemini(id="gemini-2.5-flash")

agent = Agent(
    name="my_agent",
    model=model,   
    markdown=True,
    stream=True
)

agent.print_response(
    input="What is the capital of France and please provide a brief description of the city."
)
agent.print_response(
    input="tell me what topic am i taking about?"
)