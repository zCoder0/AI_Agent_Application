
from .state import State 
from .models import llm_with_tools 
from .prompt import SYSTEM_PROMPT

from langchain_core.messages import HumanMessage

def assistant(state: State):
    # ✅ Correct: Pass the list of messages directly
    response = llm_with_tools.invoke(state["messages"])
    
    # (If you have a system prompt, prepend it like this instead:)
    # sys_msg = SystemMessage(content="Your system prompt here")
    # response = llm_with_tools.invoke([sys_msg] + state["messages"])
    
    return {"messages": [response]}

    