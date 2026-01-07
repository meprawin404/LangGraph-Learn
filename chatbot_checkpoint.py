from dotenv import load_dotenv
from typing_extensions import TypedDict
from typing import Annotated
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, START, END
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.mongodb import MongoDBSaver
 
load_dotenv()

llm = init_chat_model(
    model="gpt-4.1-mini",
    model_provider="openai"
)

class State(TypedDict):
    messages: Annotated[list, add_messages]


def chatbot(state: State):
    response = llm.invoke(state.get("messages"))
    return {"messages": [response]}



graph_builder = StateGraph(State)

graph_builder.add_node("chatbot", chatbot)


graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)


def compile_graph_with_checkpoint(checkpointer):
    graph = graph_builder.compile(checkpointer=checkpointer)
    return graph

DB_URI = "mongodb://127.0.0.1:27017/langgraph"
with MongoDBSaver.from_conn_string(DB_URI) as checkpointer:
    graph = compile_graph_with_checkpoint(checkpointer= checkpointer)

    config = {
        "configurable":{
            "thread_id": "prawin"
        }
    }

    # updated_state = graph.invoke(
    #     State({"messages": "what is my name?"}),
    #     config
    # )

    # for pretty msg
    for chunk in graph.stream (
        State({"messages": "what is my name?"}),
        config,
        stream_mode="values"
    ):
        chunk["messages"][-1].pretty_print()
    