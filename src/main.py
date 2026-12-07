
from langgraph.graph import StateGraph, START, END 
from langgraph.prebuilt import ToolNode ,tools_condition

from src.agent.state import State
from src.agent.node import assistant

from src.tools.operator_tools import operator_tools

from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

def build_graph():

    builder = StateGraph(State)

    builder.add_node("assistant",assistant)
    builder.add_node("tools", ToolNode(operator_tools))

    builder.add_edge(START, "assistant")
    builder.add_conditional_edges("assistant",tools_condition)
    builder.add_edge("tools", "assistant")
    builder.add_edge("assistant", END)

    return builder.compile()

graph = build_graph()

memory =[] # 

"""

Human: Please multiply 3.5 and 2.1
AI: Sure! The result of multiplying 3.5 and 2.1 is 7.35.
Human: Please divide 10 by 2
AI: The result of dividing 10 by 2 is 5.0.

"""
if __name__ == "__main__":
    input_text = "Please multiply 3.5 and 2.1"

    while True:
        input_text = input("You: ")
        if input_text.lower() in ["exit", "quit"]:
            break
        message = HumanMessage(content=input_text)
        memory.append(message)
        print(memory[-10:])
        response = graph.invoke({"messages": memory[-10: ]})
        print(response)
        for r in response['messages']:
            r.pretty_print()
        memory.append(response['messages'][-1])
    print("thank you for using the AI Agent Application. Goodbye!")