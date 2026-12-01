from dotenv import load_dotenv
from langchain_groq import ChatGroq
from src.tools.operator_tools import operator_tools

load_dotenv()

llm = ChatGroq(
    model_name = "openai/gpt-oss-20b",
    temperature=0,
    timeout=30,
    max_retries=3,  # Fixed from max_tries
)

llm_with_tools = llm.bind_tools(operator_tools)
