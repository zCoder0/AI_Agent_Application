
from langgraph.graph import StateGraph, START, END 
from langgraph.prebuilt import ToolNode ,tools_condition

from src.agent.state import State
from src.agent.node import assistant

from src.tools.operator_tools import operator_tools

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


if __name__ == "__main__":
    input_text = "Please multiply 3.5 and 2.1"
    response = graph.invoke({"messages": [input_text]})
    for r in response['messages']:
        r.pretty_print()