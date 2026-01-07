from typing import Optional, Literal

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from openai import OpenAI
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END

load_dotenv()

Client = OpenAI()

class State(TypedDict):
    user_query: str
    llm_output: Optional[str]
    is_good: Optional[bool]

# llm = init_chat_model(
#     model="gpt-4.1-mini",
#     model_provider="openai"
# )

def chatbot(state: State):
    response = Client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "user", "content": state.get("user_query")}
        ]
    )

    state["llm_output"] = response.choices[0].message.content
    return state

def evalaute_response(state: State) -> Literal["chatbot_gemini", "end_node"]:
    if False:
        return "end_node"
    return "chatbot_gemini" 
    
def chatbot_gemini(state: State):
    response = Client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "user", "content": state.get("user_query")}
        ]
    )

    state["llm_output"] = response.choices[0].message.content
    return state

def end_node(state: State):
    return state


graph_builder = StateGraph(State)

graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("chatbot_gemini", chatbot_gemini)
graph_builder.add_node("evalaute_response", evalaute_response)
graph_builder.add_node("end_node", end_node)
 

graph_builder.add_edge(START, "chatbot")
graph_builder.add_conditional_edges("chatbot", evalaute_response )

graph_builder.add_edge("chatbot_gemini", "end_node")
graph_builder.add_edge("end_node", END)

graph = graph_builder.compile()

updated_state = graph.invoke(State({"user_query": "how is science very deeply related to math"}))

print("updated state", updated_state)