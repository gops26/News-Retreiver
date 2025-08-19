
import random
import json
from typing_extensions import TypedDict
from typing import Annotated
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langchain_tavily import TavilySearch
from main import llm
from langgraph.prebuilt import ToolNode, tools_condition
from dotenv import load_dotenv
import os
load_dotenv()


def output_parser(tool_message):
    raw_content = tool_message.content
    parsed_data = json.loads(raw_content)
    results = parsed_data["results"]

    message = results[0]["content"] if results else None
    return message


class State(TypedDict):
    messages: Annotated[list, add_messages]


workflow = StateGraph(State)
tool = TavilySearch(api_key=os.environ["tavily_api_key"], max_results=2)
tools = [tool]
llm_tools = llm.bind_tools(tools)


def chatbot(state: State):
    message = llm_tools.invoke(input=state["messages"])
    return {"messages": message}


workflow.add_node(node="chatbot", action=chatbot)

tool_node = ToolNode([tool])

workflow.add_node("tools", tool_node)
workflow.add_conditional_edges(
    "chatbot",
    path=tools_condition,
)
workflow.add_edge("tools", "chatbot")
workflow.add_edge(START, "chatbot")

Graph = workflow.compile()
# content = Graph.invoke(input={"messages": "use tools to search coolie"})[
#     "messages"][-1].content
# print(content)
# # while True:
#     test_stream(user_input := input())
#     if user_input == "q":
#         break
