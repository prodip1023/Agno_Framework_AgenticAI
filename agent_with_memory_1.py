from agno.agent import Agent
from agno.models.google import Gemini
from dotenv import load_dotenv
from agno.db.in_memory import InMemoryDb

load_dotenv()
llm = Gemini(id="gemini-2.5-flash")

# add session id
session_id = "session_1"

# add db
db = InMemoryDb()

agent = Agent(
    name="agent_with_memory",
    model=llm,
    db=db,
    session_id=session_id,
    add_history_to_context=True,
    num_history_messages=10,
    stream=True,
    markdown=True
    
)

agent.print_response(input="Hi,My name is Prodip")
agent.print_response(input="What is my name?")
agent.print_response(input="What is the capital of France")
agent.print_response(input="tell me what topic am i taking about?")
agent.print_response(input="What is my name?")


messages = agent.get_chat_history(session_id=session_id)
print(messages)

